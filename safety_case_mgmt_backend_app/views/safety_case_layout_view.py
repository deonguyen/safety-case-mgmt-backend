from rest_framework import viewsets

from safety_case_mgmt_backend_app.models.safety_case_layout_model import (
    SafetyCaseLayoutModel,
)
from safety_case_mgmt_backend_app.serializers.safety_case_layout_serializer import (
    SafetyCaseLayoutSerializer,
)


class SafetyCaseLayoutViewSet(viewsets.ModelViewSet):
    """ViewSet for SafetyCaseLayout."""

    queryset = SafetyCaseLayoutModel.objects.all()
    serializer_class = SafetyCaseLayoutSerializer