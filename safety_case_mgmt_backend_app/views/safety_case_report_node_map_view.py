from rest_framework import filters, viewsets
from rest_framework.permissions import IsAuthenticated

from safety_case_mgmt_backend_app.models.safety_case_report_node_map_model import (
    SafetyCaseReportNodeMapModel,
)
from safety_case_mgmt_backend_app.serializers.safety_case_report_node_map_serializer import (
    SafetyCaseReportNodeMapSerializer,
)


class SafetyCaseReportNodeMapViewSet(viewsets.ModelViewSet):
    queryset = SafetyCaseReportNodeMapModel.objects.all().select_related(
        "project", "safety_case_report", "safety_case_report_node", "safety_case"
    )
    serializer_class = SafetyCaseReportNodeMapSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [filters.OrderingFilter]
    ordering_fields = ["created_time"]