from rest_framework.routers import DefaultRouter

from safety_case_mgmt_backend_app.views.safety_case_comment_snapshot_view import (
    SafetyCaseCommentSnapshotViewSet,
)

router = DefaultRouter()
router.register(
    r"safetycasecommentsnapshots",
    SafetyCaseCommentSnapshotViewSet,
    basename="safetycasecommentsnapshot",
)

urlpatterns = router.urls