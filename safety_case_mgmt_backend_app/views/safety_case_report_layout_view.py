import django_filters
from rest_framework import permissions, status, viewsets
from rest_framework.pagination import PageNumberPagination
from rest_framework.response import Response

from safety_case_mgmt_backend_app.models.safety_case_report_layout_model import (
    SafetyCaseReportLayoutModel,
)
from safety_case_mgmt_backend_app.serializers.safety_case_report_layout_serializer import (
    SafetyCaseReportLayoutSerializer,
)


class StandardResultsSetPagination(PageNumberPagination):
    page_size = None
    page_size_query_param = "page_size"
    max_page_size = None


class SafetyCaseReportLayoutViewSet(viewsets.ModelViewSet):
    """API endpoint that allows safety case report layouts to be viewed or edited."""

    queryset = SafetyCaseReportLayoutModel.objects.select_related(
        "user", "project", "safety_case_report"
    ).all()
    serializer_class = SafetyCaseReportLayoutSerializer
    pagination_class = StandardResultsSetPagination
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [django_filters.rest_framework.DjangoFilterBackend]
    filterset_fields = [
        "project",
        "project_id",
        "user",
        "user_id",
        "safety_case_report",
        "safety_case_report_id",
    ]

    def create(self, request, *args, **kwargs):
        try:
            mutable_data = request.data.copy()

            for field in ["project", "safety_case_report", "user"]:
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

            for field in ["project", "safety_case_report", "user"]:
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