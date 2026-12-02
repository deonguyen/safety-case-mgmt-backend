from rest_framework import serializers

from safety_case_mgmt_backend_app.models.gsn_relationship_model import (
    GsnRelationshipModel,
)


class GsnRelationshipSerializer(serializers.ModelSerializer):
    """Serializer for the GsnRelationship model."""

    class Meta:
        """Meta class for GsnRelationshipSerializer."""

        model = GsnRelationshipModel
        fields = "__all__"
