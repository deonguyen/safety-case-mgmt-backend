from rest_framework.routers import DefaultRouter

from safety_case_mgmt_backend_app.views.safety_case_level_view import SafetyCaseLevelViewSet

router = DefaultRouter()
router.register(r"safetycaselevels", SafetyCaseLevelViewSet, basename="safetycaselevel")

urlpatterns = router.urls
