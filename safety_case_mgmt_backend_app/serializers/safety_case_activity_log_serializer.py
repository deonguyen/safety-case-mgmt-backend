from rest_framework import serializers

from safety_case_mgmt_backend_app.models.safety_case_activity_log_model import (
    SafetyCaseActivityLogModel,
)


class SafetyCaseActivityLogSerializer(serializers.ModelSerializer):
    """Serializer for the SafetyCaseActivityLog model."""

    class Meta:
        """Meta class for SafetyCaseActivityLogSerializer."""

        model = SafetyCaseActivityLogModel
        fields = "__all__"