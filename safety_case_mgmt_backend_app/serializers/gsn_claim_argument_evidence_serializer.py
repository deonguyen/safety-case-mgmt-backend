from safety_case_mgmt_backend_app.models.gsn_claim_argument_evidence_model import (
    GsnClaimArgumentEvidenceModel,
)
from safety_case_mgmt_backend_app.serializers.audit_base_serializer import (
    AuditBaseSerializer,
)
from rest_framework import serializers


class GsnClaimArgumentEvidenceSerializer(AuditBaseSerializer):
    """Serializer for the GsnClaimArgumentEvidence model."""

    class Meta:
        """Meta class for GsnClaimArgumentEvidenceSerializer."""

        model = GsnClaimArgumentEvidenceModel
        fields = "__all__"