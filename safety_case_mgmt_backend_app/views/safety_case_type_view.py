import django_filters
from rest_framework import permissions, viewsets
from rest_framework.pagination import PageNumberPagination

from safety_case_mgmt_backend_app.models.safety_case_type_model import (
    SafetyCaseTypeModel,
)
from safety_case_mgmt_backend_app.serializers.safety_case_type_serializer import (
    SafetyCaseTypeSerializer,
)


class StandardResultsSetPagination(PageNumberPagination):
    page_size = None
    page_size_query_param = "page_size"
    max_page_size = None


class SafetyCaseTypeViewSet(viewsets.ModelViewSet):
    """API endpoint that allows safety case types to be viewed or edited."""

    queryset = SafetyCaseTypeModel.objects.all()
    serializer_class = SafetyCaseTypeSerializer
    pagination_class = StandardResultsSetPagination
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [django_filters.rest_framework.DjangoFilterBackend]
    filterset_fields = ["code", "name"]

    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user, modified_by=self.request.user)

    def perform_update(self, serializer):
        serializer.save(modified_by=self.request.user)
