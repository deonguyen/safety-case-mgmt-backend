from rest_framework.routers import DefaultRouter

from safety_case_mgmt_backend_app.views.safety_case_type_view import SafetyCaseTypeViewSet

router = DefaultRouter()
router.register(r"safetycasetypes", SafetyCaseTypeViewSet, basename="safetycasetype")

urlpatterns = router.urls
