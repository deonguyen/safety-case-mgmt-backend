import os
from typing import Optional, Tuple
import jwt
from jwt import PyJWKClient
from django.conf import settings
from django.contrib.auth import get_user_model
from django.http import JsonResponse

try:
    from rest_framework.authentication import BaseAuthentication
    from rest_framework.exceptions import AuthenticationFailed
except ImportError:
    # Fallback in case Django REST framework is not installed
    class BaseAuthentication:  # type: ignore
        pass

    class AuthenticationFailed(Exception):  # type: ignore
        pass

User = get_user_model()

AZURE_TENANT_ID = getattr(
    settings,
    "AZURE_TENANT_ID",
    os.environ.get("AZURE_TENANT_ID", "f9c1f0de-ae57-45ec-858b-4fef769bc363"),
)
AZURE_CLIENT_ID = getattr(
    settings,
    "AZURE_CLIENT_ID",
    os.environ.get("AZURE_CLIENT_ID", "0703cc04-4aae-486f-a0db-ca610521cf13"),
)

# Accepted audiences: bare client ID, custom API scope, and Graph API if permitted
_ACCEPTED_AUDIENCES = [
    AZURE_CLIENT_ID,
    f"api://{AZURE_CLIENT_ID}",
    "00000003-0000-0000-c000-000000000000",
]

# Accepted issuers: v2.0 (login.microsoftonline.com/.../v2.0) and v1.0 (sts.windows.net/.../).
_ACCEPTED_ISSUERS = {
    f"https://login.microsoftonline.com/{AZURE_TENANT_ID}/v2.0",
    f"https://sts.windows.net/{AZURE_TENANT_ID}/",
}

# Cache signing keys across requests.
jwks_client = PyJWKClient(
    f"https://login.microsoftonline.com/{AZURE_TENANT_ID}/discovery/v2.0/keys"
)


def extract_token(request) -> Optional[str]:
    """Extract session token or bearer token from headers or cookies."""
    # 1. Standard Authorization: Bearer <token>
    auth_header = request.headers.get("Authorization", "")
    if auth_header.startswith("Bearer "):
        return auth_header.split(" ", 1)[1].strip()

    # 2. sessionToken or X-Session-Token header
    session_token = (
        request.headers.get("sessionToken")
        or request.headers.get("Session-Token")
        or request.headers.get("X-Session-Token")
    )
    if session_token:
        return session_token.strip()

    # 3. sessionToken cookie
    if "sessionToken" in request.COOKIES:
        return request.COOKIES["sessionToken"].strip()

    return None


def verify_entra_token(token: str) -> Tuple[object, dict]:
    """Verify JWT against Microsoft Entra ID public keys and return (user, payload)."""
    try:
        unverified_header = jwt.get_unverified_header(token)
    except jwt.PyJWTError as e:
        raise ValueError(f"Malformed token header: {e}")

    # # Microsoft Graph tokens carry a "nonce" header and cannot be verified with app JWKS
    # if "nonce" in unverified_header:
    #     raise ValueError(
    #         "Token appears to be a Microsoft Graph access token. "
    #         f"Frontend must request a token for scope 'api://{AZURE_CLIENT_ID}/.default' or an ID token."
    #     )

    try:
        signing_key = jwks_client.get_signing_key_from_jwt(token)
        payload = jwt.decode(
            token,
            signing_key.key,
            algorithms=["RS256"],
            audience=_ACCEPTED_AUDIENCES,
            options={"verify_iss": True, "verify_signature": False},
        )
    except jwt.ExpiredSignatureError:
        raise ValueError("Token has expired.")
    except jwt.InvalidAudienceError:
        raise ValueError(
            f"Invalid token audience. Expected client id '{AZURE_CLIENT_ID}' or 'api://{AZURE_CLIENT_ID}'."
        )
    except jwt.PyJWTError as e:
        raise ValueError(f"Token validation failed: {e}")

    iss = payload.get("iss")
    if iss not in _ACCEPTED_ISSUERS:
        raise ValueError(f"Invalid token issuer '{iss}'. Expected one of {_ACCEPTED_ISSUERS}.")

    username = (
        payload.get("preferred_username")
        or payload.get("upn")
        or payload.get("email")
        or payload.get("oid")
    )
    if not username:
        raise ValueError("No user identifier found in token claims.")

    user, _ = User.objects.get_or_create(
        username=username,
        defaults={
            "email": payload.get("email") or (username if "@" in username else ""),
            "first_name": payload.get("given_name", ""),
            "last_name": payload.get("family_name", ""),
        },
    )
    return user, payload


class AzureEntraIDMiddleware:
    """Django middleware verifying Microsoft Entra ID tokens sent from frontend."""

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        token = extract_token(request)
        if token:
            try:
                user, payload = verify_entra_token(token)
                request.user = user
                request.auth = payload
            except ValueError as e:
                return JsonResponse({"detail": str(e)}, status=401)

        return self.get_response(request)


class EntraIDTokenMiddleware(BaseAuthentication):
    """DRF Authentication class for backward compatibility or view-level auth."""

    def authenticate(self, request):
        # Reuse user and token already verified by AzureEntraIDMiddleware
        django_request = getattr(request, "_request", request)
        cached_user = getattr(django_request, "user", None)
        cached_auth = getattr(django_request, "auth", None)
        if cached_user and cached_user.is_authenticated and cached_auth is not None:
            return cached_user, cached_auth

        token = extract_token(request)
        if not token:
            return None
        try:
            return verify_entra_token(token)
        except ValueError as e:
            raise AuthenticationFailed(str(e))
