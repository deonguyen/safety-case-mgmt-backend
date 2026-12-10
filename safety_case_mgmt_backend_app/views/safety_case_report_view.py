from rest_framework import filters, viewsets
from rest_framework.permissions import IsAuthenticated

from safety_case_mgmt_backend_app.models.safety_case_report_model import (
    SafetyCaseReportModel,
)
from safety_case_mgmt_backend_app.serializers.safety_case_report_serializer import (
    SafetyCaseReportSerializer,
)


class SafetyCaseReportViewSet(viewsets.ModelViewSet):
    queryset = SafetyCaseReportModel.objects.all().select_related(
        "reporter", "reviewer", "project", "status"
    )
    serializer_class = SafetyCaseReportSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ["title", "version"]
    ordering_fields = ["created_time", "title"]