from rest_framework import serializers

from safety_case_mgmt_backend_app.models.gsn_element_model import GsnElementModel
from safety_case_mgmt_backend_app.models.project_model import ProjectModel
from safety_case_mgmt_backend_app.models.safety_case_level_model import SafetyCaseLevelModel
from safety_case_mgmt_backend_app.models.safety_case_model import SafetyCaseModel
from safety_case_mgmt_backend_app.models.safety_case_report_model import SafetyCaseReportModel
from safety_case_mgmt_backend_app.models.safety_case_report_node_model import (
    SafetyCaseReportNodeModel,
)
from safety_case_mgmt_backend_app.models.safety_case_status_model import SafetyCaseStatusModel
from safety_case_mgmt_backend_app.services.azure_auth_middleware import User


class SafetyCaseReportNodeSerializer(serializers.ModelSerializer):
    """Serializer for the SafetyCaseReportNode model."""
    owner_id = serializers.PrimaryKeyRelatedField(
        queryset=User.objects.all(), source="owner"
    )

    level_id = serializers.PrimaryKeyRelatedField(
        queryset=SafetyCaseLevelModel.objects.all(), source="level"
    )
    type_id = serializers.PrimaryKeyRelatedField(
        queryset=GsnElementModel.objects.all(), source="type"
    )

    parent_id = serializers.PrimaryKeyRelatedField(
        queryset=SafetyCaseReportNodeModel.objects.all(),
        source="parent",
        allow_null=True,
        required=False,
    )

    project_id = serializers.PrimaryKeyRelatedField(
        queryset=ProjectModel.objects.all(), source="project"
    )

    status_id = serializers.PrimaryKeyRelatedField(
        queryset=SafetyCaseStatusModel.objects.all(),
        source="status",
        allow_null=True,
        required=False,
    )
    
    safety_case_report_id = serializers.PrimaryKeyRelatedField(
        queryset=SafetyCaseReportModel.objects.all(),
        source="safety_case_report",
        required=False,
        allow_null=True,
    )
    
    class Meta:
        """Meta class for SafetyCaseReportNodeSerializer."""

        model = SafetyCaseReportNodeModel
        fields = "__all__"