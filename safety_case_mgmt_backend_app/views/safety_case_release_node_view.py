from rest_framework import filters, viewsets
from rest_framework.permissions import IsAuthenticated

from safety_case_mgmt_backend_app.models.safety_case_release_node_model import (
    SafetyCaseReleaseNodeModel,
)
from safety_case_mgmt_backend_app.serializers.safety_case_release_node_serializer import (
    SafetyCaseReleaseNodeSerializer,
)


class SafetyCaseReleaseNodeViewSet(viewsets.ModelViewSet):
    queryset = SafetyCaseReleaseNodeModel.objects.all().select_related(
        "level", "owner", "parent", "project", "safety_case_release", "type"
    )
    serializer_class = SafetyCaseReleaseNodeSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ["code", "name", "statement", "version"]
    ordering_fields = ["code", "name", "created_time"]