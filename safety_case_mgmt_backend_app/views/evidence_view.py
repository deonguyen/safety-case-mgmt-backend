import django_filters
from rest_framework import permissions, viewsets
from rest_framework.pagination import PageNumberPagination

from safety_case_mgmt_backend_app.models.evidence_model import EvidenceModel
from safety_case_mgmt_backend_app.serializers.evidence_serializer import (
    EvidenceSerializer,
)


class StandardResultsSetPagination(PageNumberPagination):
    page_size = None
    page_size_query_param = "page_size"
    max_page_size = None


class EvidenceViewSet(viewsets.ModelViewSet):
    """API endpoint that allows evidence to be viewed or edited."""

    queryset = EvidenceModel.objects.select_related("owner", "goal_criteria").all()
    serializer_class = EvidenceSerializer
    pagination_class = StandardResultsSetPagination
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [django_filters.rest_framework.DjangoFilterBackend]
    filterset_fields = ["goal_criteria_id", "owner_id", "version"]

    def perform_create(self, serializer):
        user = self.request.user if self.request.user.is_authenticated else None
        serializer.save(created_by=user, modified_by=user)

    def perform_update(self, serializer):
        user = self.request.user if self.request.user.is_authenticated else None
        serializer.save(modified_by=user)