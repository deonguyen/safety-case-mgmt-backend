from rest_framework import serializers

from safety_case_mgmt_backend_app.models.project_model import ProjectModel
from safety_case_mgmt_backend_app.models.safety_case_release_node_attachment import (
    SafetyCaseReleaseNodeAttachmentModel,
)
from safety_case_mgmt_backend_app.models.safety_case_release_node_model import (
    SafetyCaseReleaseNodeModel,
)
from safety_case_mgmt_backend_app.serializers.audit_base_serializer import (
    AuditBaseSerializer,
)


class SafetyCaseReleaseNodeAttachmentSerializer(AuditBaseSerializer):
    """Serializer for the SafetyCaseReleaseNodeAttachment model."""

    project_id = serializers.PrimaryKeyRelatedField(
        queryset=ProjectModel.objects.all(), source="project"
    )
    safety_case_release_node_id = serializers.PrimaryKeyRelatedField(
        queryset=SafetyCaseReleaseNodeModel.objects.all(),
        source="safety_case_release_node",
    )

    class Meta:
        """Meta class for SafetyCaseReleaseNodeAttachmentSerializer."""

        model = SafetyCaseReleaseNodeAttachmentModel
        fields = "__all__"
