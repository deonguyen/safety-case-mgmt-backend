from rest_framework.routers import DefaultRouter

from safety_case_mgmt_backend_app.views.safety_case_release_node_view import (
    SafetyCaseReleaseNodeViewSet,
)

router = DefaultRouter()
router.register(
    r"safetycasereleasenodes", SafetyCaseReleaseNodeViewSet, basename="safetycasereleasenodes"
)

urlpatterns = router.urls