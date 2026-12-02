from rest_framework import serializers

from safety_case_mgmt_backend_app.models.safety_case_level_model import (
    SafetyCaseLevelModel,
)


class SafetyCaseLevelSerializer(serializers.ModelSerializer):
    """Serializer for the SafetyCaseLevel model."""

    class Meta:
        """Meta class for SafetyCaseLevelSerializer."""

        model = SafetyCaseLevelModel
        fields = "__all__"
