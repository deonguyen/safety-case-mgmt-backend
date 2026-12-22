from rest_framework.routers import DefaultRouter

from safety_case_mgmt_backend_app.views.safety_case_view import SafetyCaseViewSet

router = DefaultRouter()
router.register(r"safetycases", SafetyCaseViewSet, basename="safetycases")

urlpatterns = router.urls