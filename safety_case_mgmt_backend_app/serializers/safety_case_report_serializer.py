from safety_case_mgmt_backend_app.models.safety_case_report_model import (
    SafetyCaseReportModel,
)
from safety_case_mgmt_backend_app.serializers.audit_base_serializer import (
    AuditBaseSerializer,
)


class SafetyCaseReportSerializer(AuditBaseSerializer):
    class Meta:
        model = SafetyCaseReportModel
        fields = "__all__"
        read_only_fields = AuditBaseSerializer.Meta.read_only_fields