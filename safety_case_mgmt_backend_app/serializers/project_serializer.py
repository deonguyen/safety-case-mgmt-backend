from rest_framework import serializers

from safety_case_mgmt_backend_app.models.project_model import ProjectModel
from safety_case_mgmt_backend_app.serializers.audit_base_serializer import (
    AuditBaseSerializer,
)


class ProjectSerializer(AuditBaseSerializer):
    """Serializer for the Project model."""

    owner_id = serializers.ReadOnlyField(source="owner.id")
    owner_email = serializers.ReadOnlyField(source="owner.email")
    owner_firstname = serializers.ReadOnlyField(source="owner.first_name")
    owner_lastname = serializers.ReadOnlyField(source="owner.last_name")
    owner_username = serializers.ReadOnlyField(source="owner.username")

    class Meta:
        """Meta class for ProjectSerializer."""

        model = ProjectModel
        fields = "__all__"
