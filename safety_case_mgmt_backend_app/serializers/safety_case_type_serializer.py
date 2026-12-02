from rest_framework import serializers

from safety_case_mgmt_backend_app.models.safety_case_type_model import (
    SafetyCaseTypeModel,
)


class SafetyCaseTypeSerializer(serializers.ModelSerializer):
    """Serializer for the SafetyCaseType model."""

    class Meta:
        """Meta class for SafetyCaseTypeSerializer."""

        model = SafetyCaseTypeModel
        fields = "__all__"
