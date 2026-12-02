import django_filters
from rest_framework import permissions, viewsets
from rest_framework.pagination import PageNumberPagination

from safety_case_mgmt_backend_app.models.gsn_modular_dialectic_model import (
    GsnModularDialecticModel,
)
from safety_case_mgmt_backend_app.serializers.gsn_modular_dialectic_serializer import (
    GsnModularDialecticSerializer,
)


class StandardResultsSetPagination(PageNumberPagination):
    page_size = None
    page_size_query_param = "page_size"
    max_page_size = None


class GsnModularDialecticViewSet(viewsets.ModelViewSet):
    """API endpoint that allows GSN modular and dialectic elements to be viewed or edited."""

    queryset = GsnModularDialecticModel.objects.all()
    serializer_class = GsnModularDialecticSerializer
    pagination_class = StandardResultsSetPagination
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [django_filters.rest_framework.DjangoFilterBackend]
    filterset_fields = ["type", "shape"]

    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user, modified_by=self.request.user)

    def perform_update(self, serializer):
        serializer.save(modified_by=self.request.user)
