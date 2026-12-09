from django.contrib.auth.models import User
from rest_framework import serializers

from safety_case_mgmt_backend_app.models.project_model import ProjectModel
from safety_case_mgmt_backend_app.models.safety_case_layout_model import (
    SafetyCaseLayoutModel,
)
from safety_case_mgmt_backend_app.serializers.audit_base_serializer import (
    AuditBaseSerializer,
)


class SafetyCaseLayoutSerializer(AuditBaseSerializer):
    """Serializer for the SafetyCaseLayout model."""

    user_id = serializers.PrimaryKeyRelatedField(
        queryset=User.objects.all(), source="user"
    )
    project_id = serializers.PrimaryKeyRelatedField(
        queryset=ProjectModel.objects.all(), source="project"
    )

    class Meta:
        """Meta class for SafetyCaseLayoutSerializer."""

        model = SafetyCaseLayoutModel
        fields = "__all__"
