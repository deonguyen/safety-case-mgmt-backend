from django.contrib.auth.models import User
from rest_framework import serializers

from safety_case_mgmt_backend_app.models.project_model import ProjectModel
from safety_case_mgmt_backend_app.models.safety_case_report_layout_model import (
    SafetyCaseReportLayoutModel,
)
from safety_case_mgmt_backend_app.models.safety_case_report_model import (
    SafetyCaseReportModel,
)


class SafetyCaseReportLayoutSerializer(serializers.ModelSerializer):
    """Serializer for the SafetyCaseReportLayout model."""

    user_id = serializers.PrimaryKeyRelatedField(
        queryset=User.objects.all(), source="user"
    )
    project_id = serializers.PrimaryKeyRelatedField(
        queryset=ProjectModel.objects.all(),
        source="project",
        required=False,
        allow_null=True,
    )
    safety_case_report_id = serializers.PrimaryKeyRelatedField(
        queryset=SafetyCaseReportModel.objects.all(), source="safety_case_report"
    )

    class Meta:
        """Meta class for SafetyCaseReportLayoutSerializer."""

        model = SafetyCaseReportLayoutModel
        fields = "__all__"