from django.contrib.auth.models import User
from safety_case_mgmt_backend_app.models.project_model import ProjectModel
from safety_case_mgmt_backend_app.models.safety_case_report_layout_model import (
    SafetyCaseReportLayoutModel,
)
from safety_case_mgmt_backend_app.models.safety_case_report_model import (
    SafetyCaseReportModel,
)
from safety_case_mgmt_backend_app.serializers.audit_base_serializer import (
    AuditBaseSerializer,
)
from rest_framework import serializers

class SafetyCaseReportLayoutSerializer(AuditBaseSerializer):
    """Serializer for the SafetyCaseReportLayout model."""

    project_id = serializers.PrimaryKeyRelatedField(
        queryset=ProjectModel.objects.all(),
        source="project",
    )
    safety_case_report_id = serializers.PrimaryKeyRelatedField(
        queryset=SafetyCaseReportModel.objects.all(), source="safety_case_report"
    )

class SafetyCaseReportLayoutSerializer(AuditBaseSerializer):
    class Meta:
        """Meta class for SafetyCaseReportLayoutSerializer."""

        model = SafetyCaseReportLayoutModel
        fields = "__all__"