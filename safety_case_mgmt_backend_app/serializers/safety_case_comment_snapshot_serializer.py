from rest_framework import serializers

from safety_case_mgmt_backend_app.models.safety_case_comment_snapshot_model import (
    SafetyCaseCommentSnapshotModel,
)


class SafetyCaseCommentSnapshotSerializer(serializers.ModelSerializer):
    """Serializer for the SafetyCaseCommentSnapshot model."""

    class Meta:
        """Meta class for SafetyCaseCommentSnapshotSerializer."""

        model = SafetyCaseCommentSnapshotModel
        fields = "__all__"