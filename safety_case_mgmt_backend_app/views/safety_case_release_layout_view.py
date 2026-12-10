from rest_framework import filters, viewsets
from rest_framework.permissions import IsAuthenticated

from safety_case_mgmt_backend_app.models.safety_case_release_layout_model import (
    SafetyCaseReleaseLayoutModel,
)
from safety_case_mgmt_backend_app.serializers.safety_case_release_layout_serializer import (
    SafetyCaseReleaseLayoutSerializer,
)


class SafetyCaseReleaseLayoutViewSet(viewsets.ModelViewSet):
    queryset = SafetyCaseReleaseLayoutModel.objects.all().select_related(
        "project", "user", "safety_case_release"
    )
    serializer_class = SafetyCaseReleaseLayoutSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [filters.OrderingFilter]
    ordering_fields = ["created_time"]