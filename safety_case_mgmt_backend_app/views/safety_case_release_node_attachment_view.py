from rest_framework import viewsets

from safety_case_mgmt_backend_app.models.safety_case_release_node_attachment import (
    SafetyCaseReleaseNodeAttachmentModel,
)
from safety_case_mgmt_backend_app.serializers.safety_case_release_node_attachment_serializer import (
    SafetyCaseReleaseNodeAttachmentSerializer,
)


class SafetyCaseReleaseNodeAttachmentViewSet(viewsets.ModelViewSet):
    """ViewSet for SafetyCaseReleaseNodeAttachment model."""

    queryset = SafetyCaseReleaseNodeAttachmentModel.objects.all()
    serializer_class = SafetyCaseReleaseNodeAttachmentSerializer