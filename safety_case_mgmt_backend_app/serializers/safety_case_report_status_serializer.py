from safety_case_mgmt_backend_app.models.safety_case_report_status_model import (
    SafetyCaseReportStatusModel,
)
from safety_case_mgmt_backend_app.serializers.audit_base_serializer import (
    AuditBaseSerializer,
)


class SafetyCaseReportStatusSerializer(AuditBaseSerializer):
    class Meta:
        model = SafetyCaseReportStatusModel
        fields = "__all__"
        read_only_fields = AuditBaseSerializer.Meta.read_only_fields