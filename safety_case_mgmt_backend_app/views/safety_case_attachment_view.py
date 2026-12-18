from rest_framework import viewsets

from safety_case_mgmt_backend_app.models.safety_case_attachment import (
    SafetyCaseAttachmentModel,
)
from safety_case_mgmt_backend_app.serializers.safety_case_attachment_serializer import (
    SafetyCaseAttachmentSerializer,
)


class SafetyCaseAttachmentViewSet(viewsets.ModelViewSet):
    """ViewSet for SafetyCaseAttachment model."""

    queryset = SafetyCaseAttachmentModel.objects.all()
    serializer_class = SafetyCaseAttachmentSerializer