from rest_framework.routers import DefaultRouter

from safety_case_mgmt_backend_app.views.gsn_modular_dialectic_view import GsnModularDialecticViewSet

router = DefaultRouter()
router.register(r"gsnmodulardialectics", GsnModularDialecticViewSet, basename="gsn-modular-dialectic")

urlpatterns = router.urls