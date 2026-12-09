import django_filters
from rest_framework import permissions, status, viewsets
from rest_framework.pagination import PageNumberPagination
from rest_framework.response import Response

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

    def create(self, request, *args, **kwargs):
        try:
            mutable_data = request.data.copy()

            for field in ["project", "reporter", "reviewer", "status"]:
                field_id = f"{field}_id"
                if field_id in mutable_data:
                    mutable_data[field] = mutable_data.get(field_id)

            serializer = self.get_serializer(data=mutable_data)
            serializer.is_valid(raise_exception=True)
            self.perform_create(serializer)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        except Exception as exc:
            error_detail = exc.detail if hasattr(exc, "detail") else str(exc)
            return Response({"error": error_detail}, status=status.HTTP_400_BAD_REQUEST)

    def update(self, request, *args, **kwargs):
        try:
            partial = kwargs.pop("partial", False)
            instance = self.get_object()

            mutable_data = request.data.copy()

            for field in ["project", "reporter", "reviewer", "status"]:
                field_id = f"{field}_id"
                if field_id in mutable_data:
                    mutable_data[field] = mutable_data.get(field_id)

            serializer = self.get_serializer(
                instance, data=mutable_data, partial=partial
            )
            serializer.is_valid(raise_exception=True)
            self.perform_update(serializer)

            if getattr(instance, "_prefetched_objects_cache", None):
                instance._prefetched_objects_cache = {}

            return Response(serializer.data)
        except Exception as exc:
            error_detail = exc.detail if hasattr(exc, "detail") else str(exc)
            return Response({"error": error_detail}, status=status.HTTP_400_BAD_REQUEST)