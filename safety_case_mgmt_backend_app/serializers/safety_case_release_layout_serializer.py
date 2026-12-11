from safety_case_mgmt_backend_app.models.project_model import ProjectModel
from safety_case_mgmt_backend_app.models.safety_case_release_layout_model import (
    SafetyCaseReleaseLayoutModel,
)
from safety_case_mgmt_backend_app.models.safety_case_release_model import SafetyCaseReleaseModel
from safety_case_mgmt_backend_app.serializers.audit_base_serializer import (
    AuditBaseSerializer,
)
from rest_framework import serializers

from safety_case_mgmt_backend_app.services.azure_auth_middleware import User


class SafetyCaseReleaseLayoutSerializer(AuditBaseSerializer):

    project_id = serializers.PrimaryKeyRelatedField(
        queryset=ProjectModel.objects.all(),
        source="project",
    )
    user_id= serializers.PrimaryKeyRelatedField(
        queryset=User.objects.all(), source="user"
    )
    safety_case_release_id= serializers.PrimaryKeyRelatedField(
        queryset=SafetyCaseReleaseModel.objects.all(), 
        source="safety_case_release"
    )
    
    class Meta:
        model = SafetyCaseReleaseLayoutModel
        fields = "__all__"