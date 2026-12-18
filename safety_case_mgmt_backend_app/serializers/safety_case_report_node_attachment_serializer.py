from rest_framework import serializers

from safety_case_mgmt_backend_app.models.project_model import ProjectModel
from safety_case_mgmt_backend_app.models.safety_case_report_node_attachment import (
    SafetyCaseReportNodeAttachmentModel,
)
from safety_case_mgmt_backend_app.models.safety_case_report_node_model import (
    SafetyCaseReportNodeModel,
)
from safety_case_mgmt_backend_app.serializers.audit_base_serializer import (
    AuditBaseSerializer,
)


class SafetyCaseReportNodeAttachmentSerializer(AuditBaseSerializer):
    """Serializer for the SafetyCaseReportNodeAttachment model."""

    project_id = serializers.PrimaryKeyRelatedField(
        queryset=ProjectModel.objects.all(), source="project"
    )
    safety_case_report_node_id = serializers.PrimaryKeyRelatedField(
        queryset=SafetyCaseReportNodeModel.objects.all(),
        source="safety_case_report_node",
    )

    class Meta:
        """Meta class for SafetyCaseReportNodeAttachmentSerializer."""

        model = SafetyCaseReportNodeAttachmentModel
        fields = "__all__"
