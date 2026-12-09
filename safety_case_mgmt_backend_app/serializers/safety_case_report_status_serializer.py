from rest_framework import serializers
from safety_case_mgmt_backend_app.models.safety_case_report_status_model import (
    SafetyCaseReportStatusModel,
)


class SafetyCaseReportStatusSerializer(serializers.ModelSerializer):
    """Serializer for the SafetyCaseReportStatus model."""
    class Meta:
        model = SafetyCaseReportStatusModel
        fields = "__all__"