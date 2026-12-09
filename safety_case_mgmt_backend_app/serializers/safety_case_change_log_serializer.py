from safety_case_mgmt_backend_app.models.safety_case_change_log_model import (
    SafetyCaseChangeLogModel,
)
from safety_case_mgmt_backend_app.serializers.audit_base_serializer import (
    AuditBaseSerializer,
)


class SafetyCaseChangeLogSerializer(AuditBaseSerializer):
    """Serializer for the SafetyCaseChangeLog model."""

    class Meta:
        """Meta class for SafetyCaseChangeLogSerializer."""

        model = SafetyCaseChangeLogModel
        fields = "__all__"