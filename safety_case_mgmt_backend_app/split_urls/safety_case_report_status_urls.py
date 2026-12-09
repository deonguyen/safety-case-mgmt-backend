from rest_framework.routers import DefaultRouter
from safety_case_mgmt_backend_app.views.safety_case_report_status_view import (
    SafetyCaseReportStatusViewSet,
)

router = DefaultRouter()
router.register(
    r"safety-case-report-statuses", SafetyCaseReportStatusViewSet, basename="safety-case-report-status"
)

urlpatterns = router.urls