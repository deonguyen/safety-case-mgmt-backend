from rest_framework.routers import DefaultRouter

from safety_case_mgmt_backend_app.views.evidence_view import EvidenceViewSet

router = DefaultRouter()
router.register(
    r"evidences", EvidenceViewSet, basename="evidence"
)

urlpatterns = router.urls