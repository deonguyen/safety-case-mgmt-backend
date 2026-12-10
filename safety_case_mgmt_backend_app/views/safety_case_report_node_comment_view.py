from rest_framework import filters, viewsets
from rest_framework.permissions import IsAuthenticated

from safety_case_mgmt_backend_app.models.safety_case_report_node_comment_model import (
    SafetyCaseReportNodeCommentModel,
)
from safety_case_mgmt_backend_app.serializers.safety_case_report_node_comment_serializer import (
    SafetyCaseReportNodeCommentSerializer,
)


class SafetyCaseReportNodeCommentViewSet(viewsets.ModelViewSet):
    queryset = SafetyCaseReportNodeCommentModel.objects.all().select_related(
        "project", "safety_case_report_node", "type"
    )
    serializer_class = SafetyCaseReportNodeCommentSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ["comment"]
    ordering_fields = ["created_time", "is_resolved"]