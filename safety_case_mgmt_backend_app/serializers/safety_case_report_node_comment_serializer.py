from safety_case_mgmt_backend_app.models.safety_case_report_node_comment_model import (
    SafetyCaseReportNodeCommentModel,
)
from safety_case_mgmt_backend_app.serializers.audit_base_serializer import (
    AuditBaseSerializer,
)


class SafetyCaseReportNodeCommentSerializer(AuditBaseSerializer):
    class Meta:
        model = SafetyCaseReportNodeCommentModel
        fields = "__all__"
        read_only_fields = AuditBaseSerializer.Meta.read_only_fields