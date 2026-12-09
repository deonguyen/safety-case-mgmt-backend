from safety_case_mgmt_backend_app.models.comment_type_model import CommentTypeModel
from safety_case_mgmt_backend_app.serializers.audit_base_serializer import (
    AuditBaseSerializer,
)
from rest_framework import serializers


class CommentTypeSerializer(AuditBaseSerializer):
    """Serializer for the CommentType model."""

    class Meta:
        """Meta class for CommentTypeSerializer."""

        model = CommentTypeModel
        fields = "__all__"