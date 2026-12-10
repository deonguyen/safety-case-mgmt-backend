from safety_case_mgmt_backend_app.models.safety_case_release_layout_model import (
    SafetyCaseReleaseLayoutModel,
)
from safety_case_mgmt_backend_app.serializers.audit_base_serializer import (
    AuditBaseSerializer,
)


class SafetyCaseReleaseLayoutSerializer(AuditBaseSerializer):
    """Serializer for the SafetyCaseReleaseLayout model."""

    class Meta:
        """Meta class for SafetyCaseReleaseLayoutSerializer."""

        model = SafetyCaseReleaseLayoutModel
        fields = "__all__"