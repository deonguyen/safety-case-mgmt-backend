from rest_framework import serializers

from safety_case_mgmt_backend_app.models.comment_type_model import CommentTypeModel
from safety_case_mgmt_backend_app.models.project_model import ProjectModel
from safety_case_mgmt_backend_app.models.safety_case_report_node_comment_model import (
    SafetyCaseReportNodeCommentModel,
)
from safety_case_mgmt_backend_app.models.safety_case_report_node_model import (
    SafetyCaseReportNodeModel,
)
from safety_case_mgmt_backend_app.serializers.audit_base_serializer import (
    AuditBaseSerializer,
)
from safety_case_mgmt_backend_app.services.azure_auth_middleware import User


class SafetyCaseReportNodeCommentSerializer(AuditBaseSerializer):
    project_id = serializers.PrimaryKeyRelatedField(queryset=ProjectModel.objects.all(), source="project")
    safety_case_report_node_id = serializers.PrimaryKeyRelatedField(queryset=SafetyCaseReportNodeModel.objects.all(), source="project")
    type_code = serializers.ReadOnlyField(source="type.code")
    type_id = serializers.PrimaryKeyRelatedField(queryset=CommentTypeModel.objects.all(), source="project")
    
    class Meta:
        model = SafetyCaseReportNodeCommentModel
        fields = "__all__"
