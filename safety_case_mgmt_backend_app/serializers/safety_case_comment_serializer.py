from rest_framework import serializers

from safety_case_mgmt_backend_app.models.comment_type_model import CommentTypeModel
from safety_case_mgmt_backend_app.models.project_model import ProjectModel
from safety_case_mgmt_backend_app.models.safety_case_comment_model import (
    SafetyCaseCommentModel,
)
from safety_case_mgmt_backend_app.models.safety_case_model import SafetyCaseModel


class SafetyCaseCommentSerializer(serializers.ModelSerializer):
    """Serializer for the SafetyCaseComment model."""

    project_id = serializers.PrimaryKeyRelatedField(
        queryset=ProjectModel.objects.all(),
        source="project",
    )
    safety_case_id = serializers.PrimaryKeyRelatedField(
        queryset=SafetyCaseModel.objects.all(), source="safety_case"
    )
    type_id = serializers.PrimaryKeyRelatedField(
        queryset=CommentTypeModel.objects.all(), source="type"
    )

    class Meta:
        """Meta class for SafetyCaseCommentSerializer."""

        model = SafetyCaseCommentModel
        fields = "__all__"