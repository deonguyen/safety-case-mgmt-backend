from rest_framework.routers import DefaultRouter

from safety_case_mgmt_backend_app.views.safety_case_release_view import (
    SafetyCaseReleaseViewSet,
)

router = DefaultRouter()
router.register(
    r"safetycasereleases", SafetyCaseReleaseViewSet, basename="safetycaserelease"
)

urlpatterns = router.urls