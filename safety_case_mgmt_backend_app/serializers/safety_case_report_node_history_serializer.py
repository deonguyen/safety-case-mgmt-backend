from rest_framework import serializers
from safety_case_mgmt_backend_app.models.project_model import ProjectModel
from safety_case_mgmt_backend_app.models.safety_case_model import SafetyCaseModel
from safety_case_mgmt_backend_app.models.safety_case_report_model import (
    SafetyCaseReportModel,
)
from safety_case_mgmt_backend_app.models.safety_case_report_node_history_model import (
    SafetyCaseReportNodeHistoryModel,
)
from safety_case_mgmt_backend_app.models.safety_case_report_node_model import (
    SafetyCaseReportNodeModel,
)


class SafetyCaseReportNodeHistorySerializer(serializers.ModelSerializer):
    project_id = serializers.PrimaryKeyRelatedField(
        queryset=ProjectModel.objects.all(), source="project"
    )
    safety_case_id = serializers.PrimaryKeyRelatedField(
        queryset=SafetyCaseModel.objects.all(),
        source="safety_case",
    )
    safety_case_report_id = serializers.PrimaryKeyRelatedField(
        queryset=SafetyCaseReportModel.objects.all(),
        source="safety_case_report",
    )
    safety_case_report_node_id = serializers.PrimaryKeyRelatedField(
        queryset=SafetyCaseReportNodeModel.objects.all(),
        source="safety_case_report_node",
    )

    class Meta:
        model = SafetyCaseReportNodeHistoryModel
        fields = "__all__"
