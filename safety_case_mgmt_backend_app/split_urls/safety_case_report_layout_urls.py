from rest_framework.routers import DefaultRouter

from safety_case_mgmt_backend_app.views.safety_case_report_layout_view import (
    SafetyCaseReportLayoutViewSet,
)

router = DefaultRouter()
router.register(
    r"safetycasereportlayouts",
    SafetyCaseReportLayoutViewSet,
    basename="safetycasereportlayouts",
)

urlpatterns = router.urls