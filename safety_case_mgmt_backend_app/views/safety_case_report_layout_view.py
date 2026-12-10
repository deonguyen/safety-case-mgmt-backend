from rest_framework import filters, viewsets
from rest_framework.permissions import IsAuthenticated

from safety_case_mgmt_backend_app.models.safety_case_report_layout_model import (
    SafetyCaseReportLayoutModel,
)
from safety_case_mgmt_backend_app.serializers.safety_case_report_layout_serializer import (
    SafetyCaseReportLayoutSerializer,
)


class SafetyCaseReportLayoutViewSet(viewsets.ModelViewSet):
    queryset = SafetyCaseReportLayoutModel.objects.all().select_related(
        "project", "user", "safety_case_report"
    )
    serializer_class = SafetyCaseReportLayoutSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [filters.OrderingFilter]
    ordering_fields = ["created_time"]