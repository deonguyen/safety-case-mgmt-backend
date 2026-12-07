import django_filters
from rest_framework import permissions, viewsets
from rest_framework.pagination import PageNumberPagination

from safety_case_mgmt_backend_app.models.safety_case_report_node_model import (
    SafetyCaseReportNodeModel,
)
from safety_case_mgmt_backend_app.serializers.safety_case_report_node_serializer import (
    SafetyCaseReportNodeSerializer,
)


class StandardResultsSetPagination(PageNumberPagination):
    page_size = None
    page_size_query_param = "page_size"
    max_page_size = None


class SafetyCaseReportNodeViewSet(viewsets.ModelViewSet):
    """
    API endpoint that allows safety case report nodes to be viewed or edited.
    """

    queryset = SafetyCaseReportNodeModel.objects.all()
    serializer_class = SafetyCaseReportNodeSerializer
    pagination_class = StandardResultsSetPagination
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [django_filters.rest_framework.DjangoFilterBackend]
    filterset_fields = "__all__"
