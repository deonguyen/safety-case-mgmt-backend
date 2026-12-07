import django_filters
from rest_framework import permissions, viewsets
from rest_framework.pagination import PageNumberPagination

from safety_case_mgmt_backend_app.models.gsn_claim_argument_evidence_model import (
    GsnClaimArgumentEvidenceModel,
)
from safety_case_mgmt_backend_app.serializers.gsn_claim_argument_evidence_serializer import (
    GsnClaimArgumentEvidenceSerializer,
)


class StandardResultsSetPagination(PageNumberPagination):
    page_size = None
    page_size_query_param = "page_size"
    max_page_size = None


class GsnClaimArgumentEvidenceViewSet(viewsets.ModelViewSet):
    """API endpoint that allows GSN Claim, Argument, and Evidence elements to be viewed or edited."""

    queryset = GsnClaimArgumentEvidenceModel.objects.all()
    serializer_class = GsnClaimArgumentEvidenceSerializer
    pagination_class = StandardResultsSetPagination
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [django_filters.rest_framework.DjangoFilterBackend]
    filterset_fields = ["type", "shape"]

    def perform_create(self, serializer):
        user = self.request.user if self.request.user.is_authenticated else None
        serializer.save(created_by=user, modified_by=user)

    def perform_update(self, serializer):
        user = self.request.user if self.request.user.is_authenticated else None
        serializer.save(modified_by=user)