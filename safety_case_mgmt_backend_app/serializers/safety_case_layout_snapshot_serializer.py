from django.contrib.auth.models import User
from rest_framework import serializers

from safety_case_mgmt_backend_app.models.safety_case_layout_snapshot_model import (
    SafetyCaseLayoutSnapshotModel,
)
from safety_case_mgmt_backend_app.models.safety_case_snapshot_model import (
    SafetyCaseSnapshotModel,
)


class SafetyCaseLayoutSnapshotSerializer(serializers.ModelSerializer):
    """Serializer for the SafetyCaseLayoutSnapshot model."""

    user_id = serializers.PrimaryKeyRelatedField(
        queryset=User.objects.all(), source="user"
    )
    safety_case_snapshot_id = serializers.PrimaryKeyRelatedField(
        queryset=SafetyCaseSnapshotModel.objects.all(),
        source="safety_case_snapshot",
    )

    class Meta:
        """Meta class for SafetyCaseLayoutSnapshotSerializer."""

        model = SafetyCaseLayoutSnapshotModel
        fields = "__all__"