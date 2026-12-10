from safety_case_mgmt_backend_app.models.safety_case_report_node_map_model import (
    SafetyCaseReportNodeMapModel,
)
from safety_case_mgmt_backend_app.serializers.audit_base_serializer import (
    AuditBaseSerializer,
)
from rest_framework import serializers

class SafetyCaseReportNodeMapSerializer(AuditBaseSerializer):
    class Meta:
        model = SafetyCaseReportNodeMapModel
        fields = "__all__"