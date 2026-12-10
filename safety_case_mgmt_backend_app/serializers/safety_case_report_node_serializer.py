from safety_case_mgmt_backend_app.models.safety_case_report_node_model import (
    SafetyCaseReportNodeModel,
)
from safety_case_mgmt_backend_app.serializers.audit_base_serializer import (
    AuditBaseSerializer,
)


class SafetyCaseReportNodeSerializer(AuditBaseSerializer):
    class Meta:
        model = SafetyCaseReportNodeModel
        fields = "__all__"
        read_only_fields = AuditBaseSerializer.Meta.read_only_fields