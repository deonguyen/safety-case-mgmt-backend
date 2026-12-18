from rest_framework import serializers

from safety_case_mgmt_backend_app.models.safety_case_report_node_attachment import (
    SafetyCaseReportNodeAttachmentModel,
)
from safety_case_mgmt_backend_app.serializers.audit_base_serializer import (
    AuditBaseSerializer,
)


class SafetyCaseReportNodeAttachmentSerializer(AuditBaseSerializer):
    """Serializer for the SafetyCaseReportNodeAttachment model."""

    class Meta:
        """Meta class for SafetyCaseReportNodeAttachmentSerializer."""

        model = SafetyCaseReportNodeAttachmentModel
        fields = "__all__"