import django_filters
from rest_framework import permissions, viewsets
from rest_framework.pagination import PageNumberPagination

from safety_case_mgmt_backend_app.models.safety_case_report_model import (
    SafetyCaseReportModel,
)
from safety_case_mgmt_backend_app.serializers.safety_case_report_serializer import (
    SafetyCaseReportSerializer,
)


class StandardResultsSetPagination(PageNumberPagination):
    page_size = None
    page_size_query_param = "page_size"
    max_page_size = None


class SafetyCaseReportViewSet(viewsets.ModelViewSet):
    """
    API endpoint that allows safety case reports to be viewed or edited.
    """

    queryset = SafetyCaseReportModel.objects.select_related(
        "project", "reporter", "reviewer"
    ).all()
    serializer_class = SafetyCaseReportSerializer
    pagination_class = StandardResultsSetPagination
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [django_filters.rest_framework.DjangoFilterBackend]
    filterset_fields = [
        "title",
        "project",
        "project_id",
        "reporter",
        "reporter_id",
        "reviewer",
        "reviewer_id",
        "version",
    ]