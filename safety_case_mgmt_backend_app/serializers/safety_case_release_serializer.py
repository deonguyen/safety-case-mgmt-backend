from safety_case_mgmt_backend_app.models.project_model import ProjectModel
from safety_case_mgmt_backend_app.models.safety_case_release_model import (
    SafetyCaseReleaseModel,
)
from safety_case_mgmt_backend_app.models.safety_case_report_model import SafetyCaseReportModel
from safety_case_mgmt_backend_app.serializers.audit_base_serializer import (
    AuditBaseSerializer,
)
from rest_framework import serializers

class SafetyCaseReleaseSerializer(AuditBaseSerializer):
    project_id = serializers.PrimaryKeyRelatedField(
        queryset=ProjectModel.objects.all(),
        source="project",
    )
    safety_case_report_id = serializers.PrimaryKeyRelatedField(
        queryset=SafetyCaseReportModel.objects.all(), 
        source="safety_case_report"
    )

    class Meta:
        model = SafetyCaseReleaseModel
        fields = "__all__"