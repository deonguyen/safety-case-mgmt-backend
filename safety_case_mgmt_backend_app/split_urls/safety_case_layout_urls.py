from rest_framework.routers import DefaultRouter

from safety_case_mgmt_backend_app.views.safety_case_layout_view import (
    SafetyCaseLayoutViewSet,
)

router = DefaultRouter()
router.register(r"safetycaselayouts", SafetyCaseLayoutViewSet, basename="safetycaselayouts")

urlpatterns = router.urls