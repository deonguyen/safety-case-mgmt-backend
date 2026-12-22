from rest_framework.routers import DefaultRouter

from safety_case_mgmt_backend_app.views.safety_case_status_view import (
    SafetyCaseStatusViewSet,
)

router = DefaultRouter()
router.register(
    r"safetycasestatuses", SafetyCaseStatusViewSet, basename="safetycasestatuses"
)

urlpatterns = router.urls