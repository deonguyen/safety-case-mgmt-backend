from rest_framework.routers import DefaultRouter

from safety_case_mgmt_backend_app.views.safety_case_snapshot_view import (
    SafetyCaseSnapshotViewSet,
)

router = DefaultRouter()
router.register(
    r"safetycasesnapshots", SafetyCaseSnapshotViewSet, basename="safetycasesnapshot"
)

urlpatterns = router.urls