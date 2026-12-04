import django_filters
from rest_framework import permissions, viewsets
from rest_framework.pagination import PageNumberPagination

from safety_case_mgmt_backend_app.models.safety_case_layout_snapshot_model import (
    SafetyCaseLayoutSnapshotModel,
)
from safety_case_mgmt_backend_app.serializers.safety_case_layout_snapshot_serializer import (
    SafetyCaseLayoutSnapshotSerializer,
)


class StandardResultsSetPagination(PageNumberPagination):
    page_size = None
    page_size_query_param = "page_size"
    max_page_size = None


class SafetyCaseLayoutSnapshotViewSet(viewsets.ModelViewSet):
    """API endpoint that allows safety case layout snapshots to be viewed or edited."""

    queryset = SafetyCaseLayoutSnapshotModel.objects.select_related(
        "user", "safety_case_snapshot"
    ).all()
    serializer_class = SafetyCaseLayoutSnapshotSerializer
    pagination_class = StandardResultsSetPagination
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [django_filters.rest_framework.DjangoFilterBackend]
    filterset_fields = ["name", "user_id", "safety_case_snapshot_id"]

    def perform_create(self, serializer):
        user = self.request.user if self.request.user.is_authenticated else None
        serializer.save(created_by=user, modified_by=user)

    def perform_update(self, serializer):
        user = self.request.user if self.request.user.is_authenticated else None
        serializer.save(modified_by=user)