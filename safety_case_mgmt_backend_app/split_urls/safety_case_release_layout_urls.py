from rest_framework.routers import DefaultRouter

from safety_case_mgmt_backend_app.views.safety_case_release_layout_view import (
    SafetyCaseReleaseLayoutViewSet,
)

router = DefaultRouter()
router.register(
    r"safetycasereleaselayouts", SafetyCaseReleaseLayoutViewSet, basename="safetycasereleaselayouts"
)

urlpatterns = router.urls