from rest_framework.routers import DefaultRouter

from safety_case_mgmt_backend_app.views.gsn_decorator_modifier_view import GsnDecoratorModifierViewSet

router = DefaultRouter()
router.register(r"gsndecoratormodifiers", GsnDecoratorModifierViewSet, basename="gsn-decorator-modifier")

urlpatterns = router.urls