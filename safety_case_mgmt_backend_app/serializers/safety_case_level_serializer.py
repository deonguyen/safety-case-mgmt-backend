from safety_case_mgmt_backend_app.models.safety_case_level_model import (
    SafetyCaseLevelModel,
)
from safety_case_mgmt_backend_app.serializers.audit_base_serializer import (
    AuditBaseSerializer,
)
from rest_framework import serializers

class SafetyCaseLevelSerializer(AuditBaseSerializer):
    """Serializer for the SafetyCaseLevel model."""

    class Meta:
        """Meta class for SafetyCaseLevelSerializer."""

        model = SafetyCaseLevelModel
        fields = "__all__"