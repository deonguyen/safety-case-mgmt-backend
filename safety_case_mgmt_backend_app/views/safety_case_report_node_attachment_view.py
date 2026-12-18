from rest_framework import viewsets

from safety_case_mgmt_backend_app.models.safety_case_report_node_attachment import (
    SafetyCaseReportNodeAttachmentModel,
)
from safety_case_mgmt_backend_app.serializers.safety_case_report_node_attachment_serializer import (
    SafetyCaseReportNodeAttachmentSerializer,
)


class SafetyCaseReportNodeAttachmentViewSet(viewsets.ModelViewSet):
    """ViewSet for SafetyCaseReportNodeAttachment model."""

    queryset = SafetyCaseReportNodeAttachmentModel.objects.all()
    serializer_class = SafetyCaseReportNodeAttachmentSerializer