from rest_framework.routers import DefaultRouter

from safety_case_mgmt_backend_app.views.gsn_element_view import GsnElementViewSet

router = DefaultRouter()
router.register(r"gsnelements", GsnElementViewSet, basename="gsnelement")

urlpatterns = router.urls
