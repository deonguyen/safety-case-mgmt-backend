from rest_framework.routers import DefaultRouter

from safety_case_mgmt_backend_app.views.safety_case_release_node_attachment_view import (
    SafetyCaseReleaseNodeAttachmentViewSet,
)

router = DefaultRouter()
router.register(
    r"safetycasereleasenodeattachments",
    SafetyCaseReleaseNodeAttachmentViewSet,
    basename="safetycasereleasenodeattachments",
)

urlpatterns = router.urls