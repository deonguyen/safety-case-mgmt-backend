from rest_framework import serializers

from safety_case_mgmt_backend_app.models.safety_case_report_node_model import (
    SafetyCaseReportNodeModel,
)


class SafetyCaseReportNodeSerializer(serializers.ModelSerializer):
    """Serializer for the SafetyCaseReportNode model."""

    class Meta:
        """Meta class for SafetyCaseReportNodeSerializer."""

        model = SafetyCaseReportNodeModel
        fields = "__all__"