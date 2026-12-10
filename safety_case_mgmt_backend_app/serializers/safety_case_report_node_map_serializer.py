from safety_case_mgmt_backend_app.models.safety_case_report_node_map_model import (
    SafetyCaseReportNodeMapModel,
)
from safety_case_mgmt_backend_app.serializers.audit_base_serializer import (
    AuditBaseSerializer,
)


class SafetyCaseReportNodeMapSerializer(AuditBaseSerializer):
    class Meta:
        model = SafetyCaseReportNodeMapModel
        fields = "__all__"
        read_only_fields = AuditBaseSerializer.Meta.read_only_fields