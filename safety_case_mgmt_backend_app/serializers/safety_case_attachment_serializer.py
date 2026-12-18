from rest_framework import serializers

from safety_case_mgmt_backend_app.models.safety_case_attachment import (
    SafetyCaseAttachmentModel,
)
from safety_case_mgmt_backend_app.serializers.audit_base_serializer import (
    AuditBaseSerializer,
)


class SafetyCaseAttachmentSerializer(AuditBaseSerializer):
    """Serializer for the SafetyCaseAttachment model."""

    class Meta:
        """Meta class for SafetyCaseAttachmentSerializer."""

        model = SafetyCaseAttachmentModel
        fields = "__all__"