import django_filters
from rest_framework import permissions, viewsets
from rest_framework.pagination import PageNumberPagination

from safety_case_mgmt_backend_app.models.safety_case_status_model import (
    SafetyCaseStatusModel,
)
from safety_case_mgmt_backend_app.serializers.safety_case_status_serializer import (
    SafetyCaseStatusSerializer,
)

class StandardResultsSetPagination(PageNumberPagination):
    page_size = None
    page_size_query_param = "page_size"
    max_page_size = None


class SafetyCaseStatusViewSet(viewsets.ModelViewSet):
    """API endpoint that allows safety case statuses to be viewed or edited."""

    queryset = SafetyCaseStatusModel.objects.all()
    serializer_class = SafetyCaseStatusSerializer
    pagination_class = StandardResultsSetPagination
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [django_filters.rest_framework.DjangoFilterBackend]
    filterset_fields = ["code", "name"]

    def perform_create(self, serializer):
        user = self.request.user if self.request.user.is_authenticated else None
        serializer.save(created_by=user, modified_by=user)

    def perform_update(self, serializer):
        user = self.request.user if self.request.user.is_authenticated else None
        serializer.save(modified_by=user)