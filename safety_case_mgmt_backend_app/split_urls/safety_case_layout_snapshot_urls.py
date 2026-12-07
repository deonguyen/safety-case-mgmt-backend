from rest_framework.routers import DefaultRouter

from safety_case_mgmt_backend_app.views.safety_case_layout_snapshot_view import (
    SafetyCaseLayoutSnapshotViewSet,
)

router = DefaultRouter()
router.register(
    r"safetycaselayoutsnapshots",
    SafetyCaseLayoutSnapshotViewSet,
    basename="safetycaselayoutsnapshot",
)

urlpatterns = router.urls