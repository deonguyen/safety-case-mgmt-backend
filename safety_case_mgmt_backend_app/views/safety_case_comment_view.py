from rest_framework import viewsets

from safety_case_mgmt_backend_app.models.safety_case_comment_model import (
    SafetyCaseCommentModel,
)
from safety_case_mgmt_backend_app.serializers.safety_case_comment_serializer import (
    SafetyCaseCommentSerializer,
)


class SafetyCaseCommentViewSet(viewsets.ModelViewSet):
    """ViewSet for SafetyCaseComment."""

    queryset = SafetyCaseCommentModel.objects.all()
    serializer_class = SafetyCaseCommentSerializer