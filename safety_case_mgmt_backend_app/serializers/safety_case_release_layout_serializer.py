from safety_case_mgmt_backend_app.models.safety_case_release_layout_model import (
    SafetyCaseReleaseLayoutModel,
)
from safety_case_mgmt_backend_app.serializers.audit_base_serializer import (
    AuditBaseSerializer,
)


class SafetyCaseReleaseLayoutSerializer(AuditBaseSerializer):
    class Meta:
        model = SafetyCaseReleaseLayoutModel
        fields = "__all__"
        read_only_fields = AuditBaseSerializer.Meta.read_only_fields