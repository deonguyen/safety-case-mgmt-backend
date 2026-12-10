from rest_framework import filters, viewsets
from rest_framework.permissions import IsAuthenticated

from safety_case_mgmt_backend_app.models.safety_case_report_status_model import (
    SafetyCaseReportStatusModel,
)
from safety_case_mgmt_backend_app.serializers.safety_case_report_status_serializer import (
    SafetyCaseReportStatusSerializer,
)


class SafetyCaseReportStatusViewSet(viewsets.ModelViewSet):
    queryset = SafetyCaseReportStatusModel.objects.all()
    serializer_class = SafetyCaseReportStatusSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ["code", "name"]
    ordering_fields = ["code", "name", "created_time"]