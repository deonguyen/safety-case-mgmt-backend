from safety_case_mgmt_backend_app.models.safety_case_activity_log_model import (
    SafetyCaseActivityLogModel,
)
from safety_case_mgmt_backend_app.serializers.audit_base_serializer import (
    AuditBaseSerializer,
)


class SafetyCaseActivityLogSerializer(AuditBaseSerializer):
    """Serializer for the SafetyCaseActivityLog model."""

    class Meta:
        """Meta class for SafetyCaseActivityLogSerializer."""

        model = SafetyCaseActivityLogModel
        fields = "__all__"