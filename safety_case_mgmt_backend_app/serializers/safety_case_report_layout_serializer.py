from safety_case_mgmt_backend_app.models.safety_case_report_layout_model import (
    SafetyCaseReportLayoutModel,
)
from safety_case_mgmt_backend_app.serializers.audit_base_serializer import (
    AuditBaseSerializer,
)


class SafetyCaseReportLayoutSerializer(AuditBaseSerializer):
    class Meta:
        model = SafetyCaseReportLayoutModel
        fields = "__all__"
        read_only_fields = AuditBaseSerializer.Meta.read_only_fields