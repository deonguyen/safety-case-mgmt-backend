from rest_framework.routers import DefaultRouter

from safety_case_mgmt_backend_app.views.gsn_relationship_view import GsnRelationshipViewSet

router = DefaultRouter()
router.register(r"gsnrelationships", GsnRelationshipViewSet, basename="gsn-relationship")

urlpatterns = router.urls