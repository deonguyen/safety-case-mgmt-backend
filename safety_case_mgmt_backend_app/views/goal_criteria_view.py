import django_filters
from rest_framework import permissions, viewsets
from rest_framework.pagination import PageNumberPagination

from safety_case_mgmt_backend_app.models.goal_criteria_model import (
    GoalCriteriaModel,
)
from safety_case_mgmt_backend_app.serializers.goal_criteria_serializer import (
    GoalCriteriaSerializer,
)


class StandardResultsSetPagination(PageNumberPagination):
    page_size = None
    page_size_query_param = "page_size"
    max_page_size = None


class GoalCriteriaViewSet(viewsets.ModelViewSet):
    """API endpoint that allows goal criteria to be viewed or edited."""

    queryset = GoalCriteriaModel.objects.select_related("owner", "safety_case").all()
    serializer_class = GoalCriteriaSerializer
    pagination_class = StandardResultsSetPagination
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [django_filters.rest_framework.DjangoFilterBackend]
    filterset_fields = ["owner_id", "safety_case_id"]

    def perform_create(self, serializer):
        user = self.request.user if self.request.user.is_authenticated else None
        serializer.save(created_by=user, modified_by=user)

    def perform_update(self, serializer):
        user = self.request.user if self.request.user.is_authenticated else None
        serializer.save(modified_by=user)