from rest_framework import serializers

from safety_case_mgmt_backend_app.models.safety_case_status_model import (
    SafetyCaseStatusModel,
)


class SafetyCaseStatusSerializer(serializers.ModelSerializer):
    """Serializer for the SafetyCaseStatus model."""

    class Meta:
        """Meta class for SafetyCaseStatusSerializer."""

        model = SafetyCaseStatusModel
        fields = "__all__"