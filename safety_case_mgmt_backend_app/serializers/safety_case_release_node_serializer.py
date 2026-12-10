from safety_case_mgmt_backend_app.models.safety_case_release_node_model import (
    SafetyCaseReleaseNodeModel,
)
from safety_case_mgmt_backend_app.serializers.audit_base_serializer import (
    AuditBaseSerializer,
)


class SafetyCaseReleaseNodeSerializer(AuditBaseSerializer):
    class Meta:
        model = SafetyCaseReleaseNodeModel
        fields = "__all__"
        read_only_fields = AuditBaseSerializer.Meta.read_only_fields