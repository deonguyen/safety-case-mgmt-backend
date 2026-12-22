from django.urls import include, path
from rest_framework.routers import DefaultRouter
from safety_case_mgmt_backend_app.views.user_view import UserViewSet

router = DefaultRouter()
router.register(r"users", UserViewSet, basename="user")

urlpatterns = [
    path(
        "users/getuserbyemail/",
        UserViewSet.as_view({"get": "get_user_by_email"}),
        name="getuserbyemail",
    ),
    path("", include(router.urls)),
]
