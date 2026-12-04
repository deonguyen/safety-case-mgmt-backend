from rest_framework.routers import DefaultRouter

from safety_case_mgmt_backend_app.views.safety_case_status_view import (
    SafetyCaseStatusViewSet,
)

router = DefaultRouter()
router.register(
    r"safety-case-statuses", SafetyCaseStatusViewSet, basename="safety-case-status"
)

urlpatterns = router.urls