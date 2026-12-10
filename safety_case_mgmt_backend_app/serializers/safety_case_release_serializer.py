from safety_case_mgmt_backend_app.models.safety_case_release_model import (
    SafetyCaseReleaseModel,
)
from safety_case_mgmt_backend_app.serializers.audit_base_serializer import (
    AuditBaseSerializer,
)


class SafetyCaseReleaseSerializer(AuditBaseSerializer):
    class Meta:
        model = SafetyCaseReleaseModel
        fields = "__all__"
        read_only_fields = AuditBaseSerializer.Meta.read_only_fields