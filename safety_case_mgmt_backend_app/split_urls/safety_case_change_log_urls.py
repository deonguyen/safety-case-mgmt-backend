from rest_framework.routers import DefaultRouter

from safety_case_mgmt_backend_app.views.safety_case_change_log_view import (
    SafetyCaseChangeLogViewSet,
)

router = DefaultRouter()
router.register(
    r"safetycasechangelogs",
    SafetyCaseChangeLogViewSet,
    basename="safetycasechangelog",
)

urlpatterns = router.urls