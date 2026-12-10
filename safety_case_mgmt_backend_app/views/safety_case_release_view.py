from rest_framework import filters, viewsets
from rest_framework.permissions import IsAuthenticated

from safety_case_mgmt_backend_app.models.safety_case_release_model import (
    SafetyCaseReleaseModel,
)
from safety_case_mgmt_backend_app.serializers.safety_case_release_serializer import (
    SafetyCaseReleaseSerializer,
)


class SafetyCaseReleaseViewSet(viewsets.ModelViewSet):
    queryset = SafetyCaseReleaseModel.objects.all().select_related("project")
    serializer_class = SafetyCaseReleaseSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ["title", "version"]
    ordering_fields = ["created_time", "version", "title"]