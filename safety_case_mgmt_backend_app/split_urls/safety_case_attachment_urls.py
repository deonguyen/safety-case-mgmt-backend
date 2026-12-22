from rest_framework.routers import DefaultRouter

from safety_case_mgmt_backend_app.views.safety_case_attachment_view import (
    SafetyCaseAttachmentViewSet,
)

router = DefaultRouter()
router.register(
    r"safetycaseattachments",
    SafetyCaseAttachmentViewSet,
    basename="safetycaseattachments",
)

urlpatterns = router.urls