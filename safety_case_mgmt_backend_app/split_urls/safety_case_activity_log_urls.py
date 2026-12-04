from rest_framework.routers import DefaultRouter

from safety_case_mgmt_backend_app.views.safety_case_activity_log_view import (
    SafetyCaseActivityLogViewSet,
)

router = DefaultRouter()
router.register(
    r"safetycaseactivitylogs",
    SafetyCaseActivityLogViewSet,
    basename="safetycaseactivitylog",
)

urlpatterns = router.urls