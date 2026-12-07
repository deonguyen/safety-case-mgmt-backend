import django_filters
from rest_framework import permissions, viewsets
from rest_framework.pagination import PageNumberPagination

from safety_case_mgmt_backend_app.models.safety_case_snapshot_model import (
    SafetyCaseSnapshotModel,
)
from safety_case_mgmt_backend_app.serializers.safety_case_snapshot_serializer import (
    SafetyCaseSnapshotSerializer,
)


class StandardResultsSetPagination(PageNumberPagination):
    page_size = None
    page_size_query_param = "page_size"
    max_page_size = None


class SafetyCaseSnapshotViewSet(viewsets.ModelViewSet):
    """API endpoint that allows safety case snapshots to be viewed or edited."""

    queryset = SafetyCaseSnapshotModel.objects.select_related(
        "owner", "level", "type", "status"
    ).all()
    serializer_class = SafetyCaseSnapshotSerializer
    pagination_class = StandardResultsSetPagination
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [django_filters.rest_framework.DjangoFilterBackend]
    filterset_fields = [
        "code",
        "level_id",
        "level",
        "name",
        "owner_id",
        "owner",
        "parent_id",
        "parent",
        "status_id",
        "status",
        "type_id",
        "type",
        "version",
    ]

    def perform_create(self, serializer):
        user = self.request.user if self.request.user.is_authenticated else None
        serializer.save(created_by=user, modified_by=user)

    def perform_update(self, serializer):
        user = self.request.user if self.request.user.is_authenticated else None
        serializer.save(modified_by=user)