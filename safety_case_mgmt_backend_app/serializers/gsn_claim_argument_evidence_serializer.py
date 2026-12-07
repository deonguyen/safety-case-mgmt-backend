from rest_framework import serializers

from safety_case_mgmt_backend_app.models.gsn_claim_argument_evidence_model import (
    GsnClaimArgumentEvidenceModel,
)


class GsnClaimArgumentEvidenceSerializer(serializers.ModelSerializer):
    """Serializer for the GsnClaimArgumentEvidence model."""

    class Meta:
        """Meta class for GsnClaimArgumentEvidenceSerializer."""

        model = GsnClaimArgumentEvidenceModel
        fields = "__all__"