from django.contrib.auth.models import User
from rest_framework import serializers
from safety_case_mgmt_backend_app.models.project_model import ProjectModel
from safety_case_mgmt_backend_app.models.safety_case_report_model import (
    SafetyCaseReportModel,
)
from safety_case_mgmt_backend_app.models.safety_case_report_status_model import (
    SafetyCaseReportStatusModel,
)


class SafetyCaseReportSerializer(serializers.ModelSerializer):
    """Serializer for the SafetyCaseReport model."""

    reporter_id = serializers.PrimaryKeyRelatedField(
        queryset=User.objects.all(),
        source="reporter",
        required=False,
        allow_null=True,
    )
    reviewer_id = serializers.PrimaryKeyRelatedField(
        queryset=User.objects.all(),
        source="reviewer",
        required=False,
        allow_null=True,
    )
    reviewer_email = serializers.ReadOnlyField(source="reviewer.email")
    project_id = serializers.PrimaryKeyRelatedField(
        queryset=ProjectModel.objects.all(),
        source="project",
        required=False,
        allow_null=True,
    )
    created_by_id= serializers.PrimaryKeyRelatedField(
        queryset=User.objects.all(),
        source="created_by",
        required=False,
        allow_null=True,
    )
    modified_by_id =serializers.PrimaryKeyRelatedField(
        queryset=User.objects.all(),
        source="modified_by",
        required=False,
        allow_null=True,
    )
    status_id = serializers.PrimaryKeyRelatedField(
        queryset=SafetyCaseReportStatusModel.objects.all(),
        source="status",
        required=False,
        allow_null=True,
    )


    class Meta:
        """Meta class for SafetyCaseReportSerializer."""

        model = SafetyCaseReportModel
        fields = "__all__"