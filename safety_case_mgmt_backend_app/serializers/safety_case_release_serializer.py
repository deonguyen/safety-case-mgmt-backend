from rest_framework import serializers

from safety_case_mgmt_backend_app.models.safety_case_release_model import (
    SafetyCaseReleaseModel,
)


class SafetyCaseReleaseSerializer(serializers.ModelSerializer):
    """Serializer for the SafetyCaseRelease model."""

    class Meta:
        """Meta class for SafetyCaseReleaseSerializer."""

        model = SafetyCaseReleaseModel
        fields = "__all__"