from rest_framework import serializers

from safety_case_mgmt_backend_app.models.safety_case_release_node_model import (
    SafetyCaseReleaseNodeModel,
)


class SafetyCaseReleaseNodeSerializer(serializers.ModelSerializer):
    """Serializer for the SafetyCaseReleaseNode model."""

    class Meta:
        """Meta class for SafetyCaseReleaseNodeSerializer."""

        model = SafetyCaseReleaseNodeModel
        fields = "__all__"