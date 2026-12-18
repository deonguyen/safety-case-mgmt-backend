from rest_framework import serializers

from safety_case_mgmt_backend_app.models.project_model import ProjectModel
from safety_case_mgmt_backend_app.models.safety_case_attachment import (
    SafetyCaseAttachmentModel,
)
from safety_case_mgmt_backend_app.models.safety_case_model import SafetyCaseModel
from safety_case_mgmt_backend_app.serializers.audit_base_serializer import (
    AuditBaseSerializer,
)


class SafetyCaseAttachmentSerializer(AuditBaseSerializer):
    """Serializer for the SafetyCaseAttachment model."""

    project_id = serializers.PrimaryKeyRelatedField(
        queryset=ProjectModel.objects.all(), source="project"
    )
    safety_case_id = serializers.PrimaryKeyRelatedField(
        queryset=SafetyCaseModel.objects.all(), source="safety_case"
    )

    class Meta:
        """Meta class for SafetyCaseAttachmentSerializer."""

        model = SafetyCaseAttachmentModel
        fields = "__all__"
