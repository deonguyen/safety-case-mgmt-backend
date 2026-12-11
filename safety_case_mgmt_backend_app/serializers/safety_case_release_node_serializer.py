from safety_case_mgmt_backend_app.models.gsn_element_model import GsnElementModel
from safety_case_mgmt_backend_app.models.project_model import ProjectModel
from safety_case_mgmt_backend_app.models.safety_case_level_model import SafetyCaseLevelModel
from safety_case_mgmt_backend_app.models.safety_case_model import SafetyCaseModel
from safety_case_mgmt_backend_app.models.safety_case_release_model import SafetyCaseReleaseModel
from safety_case_mgmt_backend_app.models.safety_case_release_node_model import (
    SafetyCaseReleaseNodeModel,
)
from safety_case_mgmt_backend_app.models.safety_case_report_model import SafetyCaseReportModel
from safety_case_mgmt_backend_app.models.safety_case_report_node_model import SafetyCaseReportNodeModel
from safety_case_mgmt_backend_app.models.safety_case_status_model import SafetyCaseStatusModel
from safety_case_mgmt_backend_app.serializers.audit_base_serializer import (
    AuditBaseSerializer,
)
from rest_framework import serializers

from safety_case_mgmt_backend_app.services.azure_auth_middleware import User

class SafetyCaseReleaseNodeSerializer(AuditBaseSerializer):
    level_id = serializers.PrimaryKeyRelatedField(
        queryset=SafetyCaseLevelModel.objects.all(), source="level"
    )
    owner_id= serializers.PrimaryKeyRelatedField(
        queryset=User.objects.all(), source="owner"
    )
    parent_id= serializers.PrimaryKeyRelatedField(
        queryset=SafetyCaseReleaseNodeModel.objects.all(),
        source="parent",
        allow_null=True,
        required=False,
    )
    project_id= serializers.PrimaryKeyRelatedField(
        queryset=ProjectModel.objects.all(), source="project"
    )
    safety_case_id= serializers.PrimaryKeyRelatedField(
        queryset=SafetyCaseModel.objects.all(),
        source="safety_case",
    )
    safety_case_release_id  = serializers.PrimaryKeyRelatedField(
        queryset=SafetyCaseReleaseModel.objects.all(),
        source="safety_case_release",
    )
    safety_case_report_id= serializers.PrimaryKeyRelatedField(
        queryset=SafetyCaseReportModel.objects.all(),
        source="safety_case_report",
    )
    safety_case_report_node_id= serializers.PrimaryKeyRelatedField(
        queryset=SafetyCaseReportNodeModel.objects.all(),
        source="safety_case_report_node",
    )
    status_id= serializers.PrimaryKeyRelatedField(
        queryset=SafetyCaseStatusModel.objects.all(),
        source="status",
    )
    type_id= serializers.PrimaryKeyRelatedField(
        queryset=GsnElementModel.objects.all(), source="type"   
    )
        
    class Meta:
        model = SafetyCaseReleaseNodeModel
        fields = "__all__"