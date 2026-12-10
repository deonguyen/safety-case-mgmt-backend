from django.contrib.auth.models import User
from rest_framework import permissions, status, viewsets
from rest_framework.decorators import action
from rest_framework.pagination import PageNumberPagination
from rest_framework.response import Response

from safety_case_mgmt_backend_app.serializers.user_serializer import UserSerializer
import django_filters


class StandardResultsSetPagination(PageNumberPagination):
    page_size = None
    page_size_query_param = "page_size"
    max_page_size = None


class UserViewSet(viewsets.ReadOnlyModelViewSet):
    """
    API endpoint that allows users to be viewed.
    """
    queryset = User.objects.all()
    serializer_class = UserSerializer
    pagination_class = StandardResultsSetPagination
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [django_filters.rest_framework.DjangoFilterBackend]
    filterset_fields = ["username", "email", "is_active"]

    def list(self, request, *args, **kwargs):
        try:
            queryset = self.filter_queryset(self.get_queryset())
            page = self.paginate_queryset(queryset)
            if page is not None:
                serializer = self.get_serializer(page, many=True)
                return self.get_paginated_response(serializer.data)

            serializer = self.get_serializer(queryset, many=True)
            return Response(serializer.data)
        except Exception as exc:
            error_detail = exc.detail if hasattr(exc, "detail") else str(exc)
            return Response({"error": error_detail}, status=status.HTTP_400_BAD_REQUEST)

    def retrieve(self, request, *args, **kwargs):
        try:
            instance = self.get_object()
            serializer = self.get_serializer(instance)
            return Response(serializer.data)
        except Exception as exc:
            error_detail = exc.detail if hasattr(exc, "detail") else str(exc)
            return Response({"error": error_detail}, status=status.HTTP_400_BAD_REQUEST)

    @action(detail=False, methods=["get"], url_path="get_user_by_email")
    def get_user_by_email(self, request):
        try:
            email = request.query_params.get("email")
            if not email:
                return Response(
                    {"error": "The 'email' parameter is required."},
                    status=status.HTTP_400_BAD_REQUEST,
                )

            user = User.objects.filter(email__iexact=email).first()
            if not user:
                return Response(
                    {"error": "User not found."},
                    status=status.HTTP_404_NOT_FOUND,
                )

            serializer = self.get_serializer(user)
            return Response(serializer.data, status=status.HTTP_200_OK)
        except Exception as exc:
            error_detail = exc.detail if hasattr(exc, "detail") else str(exc)
            return Response({"error": error_detail}, status=status.HTTP_400_BAD_REQUEST)
