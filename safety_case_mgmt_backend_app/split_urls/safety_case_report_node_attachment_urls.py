from rest_framework.routers import DefaultRouter

from safety_case_mgmt_backend_app.views.safety_case_report_node_attachment_view import (
    SafetyCaseReportNodeAttachmentViewSet,
)

router = DefaultRouter()
router.register(
    r"safetycasereportnodeattachments",
    SafetyCaseReportNodeAttachmentViewSet,
    basename="safetycasereportnodeattachments",
)

urlpatterns = router.urls