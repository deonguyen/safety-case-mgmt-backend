from safety_case_mgmt_backend_app.models.safety_case_release_node_model import (
    SafetyCaseReleaseNodeModel,
)
from safety_case_mgmt_backend_app.serializers.audit_base_serializer import (
    AuditBaseSerializer,
)


class SafetyCaseReleaseNodeSerializer(AuditBaseSerializer):
    """Serializer for the SafetyCaseReleaseNode model."""

    class Meta:
        """Meta class for SafetyCaseReleaseNodeSerializer."""

        model = SafetyCaseReleaseNodeModel
        fields = "__all__"