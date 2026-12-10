from rest_framework.routers import DefaultRouter

from safety_case_mgmt_backend_app.views.gsn_claim_argument_evidence_view import (
    GsnClaimArgumentEvidenceViewSet,
)

router = DefaultRouter()
router.register(
    r"gsnclaimargumentevidences",
    GsnClaimArgumentEvidenceViewSet,
    basename="gsn-claim-argument-evidence",
)

urlpatterns = router.urls