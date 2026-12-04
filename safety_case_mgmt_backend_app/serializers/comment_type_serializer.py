from rest_framework import serializers

from safety_case_mgmt_backend_app.models.comment_type_model import CommentTypeModel


class CommentTypeSerializer(serializers.ModelSerializer):
    """Serializer for the CommentType model."""

    class Meta:
        """Meta class for CommentTypeSerializer."""

        model = CommentTypeModel
        fields = "__all__"