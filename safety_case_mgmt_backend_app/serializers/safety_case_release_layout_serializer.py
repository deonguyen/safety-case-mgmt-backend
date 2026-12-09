from rest_framework import serializers

from safety_case_mgmt_backend_app.models.safety_case_release_layout_model import (
    SafetyCaseReleaseLayoutModel,
)


class SafetyCaseReleaseLayoutSerializer(serializers.ModelSerializer):
    """Serializer for the SafetyCaseReleaseLayout model."""

    class Meta:
        """Meta class for SafetyCaseReleaseLayoutSerializer."""

        model = SafetyCaseReleaseLayoutModel
        fields = "__all__"