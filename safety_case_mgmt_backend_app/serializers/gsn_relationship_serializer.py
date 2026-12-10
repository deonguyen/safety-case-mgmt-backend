from safety_case_mgmt_backend_app.models.gsn_relationship_model import (
    GsnRelationshipModel,
)
from safety_case_mgmt_backend_app.serializers.audit_base_serializer import (
    AuditBaseSerializer,
)
from rest_framework import serializers

class GsnRelationshipSerializer(AuditBaseSerializer):
    """Serializer for the GsnRelationship model."""

    class Meta:
        """Meta class for GsnRelationshipSerializer."""

        model = GsnRelationshipModel
        fields = "__all__"