from rest_framework import serializers

from safety_case_mgmt_backend_app.models.safety_case_change_log_model import (
    SafetyCaseChangeLogModel,
)


class SafetyCaseChangeLogSerializer(serializers.ModelSerializer):
    """Serializer for the SafetyCaseChangeLog model."""

    class Meta:
        """Meta class for SafetyCaseChangeLogSerializer."""

        model = SafetyCaseChangeLogModel
        fields = "__all__"