from rest_framework import filters, viewsets
from rest_framework.permissions import IsAuthenticated

from safety_case_mgmt_backend_app.models.safety_case_report_node_model import (
    SafetyCaseReportNodeModel,
)
from safety_case_mgmt_backend_app.serializers.safety_case_report_node_serializer import (
    SafetyCaseReportNodeSerializer,
)


class SafetyCaseReportNodeViewSet(viewsets.ModelViewSet):
    queryset = SafetyCaseReportNodeModel.objects.all().select_related(
        "level", "owner", "parent", "project", "safety_case_report", "status", "type"
    )
    serializer_class = SafetyCaseReportNodeSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ["code", "name", "statement", "version"]
    ordering_fields = ["code", "name", "created_time"]