from django.contrib.auth.models import User
from rest_framework import serializers

from safety_case_mgmt_backend_app.models.gsn_element_model import GsnElementModel
from safety_case_mgmt_backend_app.models.safety_case_level_model import (
    SafetyCaseLevelModel,
)
from safety_case_mgmt_backend_app.models.safety_case_snapshot_model import (
    SafetyCaseSnapshotModel,
)
from safety_case_mgmt_backend_app.models.safety_case_status_model import (
    SafetyCaseStatusModel,
)


class SafetyCaseSnapshotSerializer(serializers.ModelSerializer):
    """Serializer for the SafetyCaseSnapshot model."""

    owner_id = serializers.PrimaryKeyRelatedField(
        queryset=User.objects.all(),
        source="owner",
        allow_null=True,
        required=False,
    )
    level_id = serializers.PrimaryKeyRelatedField(
        queryset=SafetyCaseLevelModel.objects.all(),
        source="level",
        allow_null=True,
        required=False,
    )
    type_id = serializers.PrimaryKeyRelatedField(
        queryset=GsnElementModel.objects.all(),
        source="type",
        allow_null=True,
        required=False,
    )
    parent_id = serializers.PrimaryKeyRelatedField(
        queryset=SafetyCaseSnapshotModel.objects.all(),
        source="parent",
        allow_null=True,
        required=False,
    )
    status_id = serializers.PrimaryKeyRelatedField(
        queryset=SafetyCaseStatusModel.objects.all(),
        source="status",
        allow_null=True,
        required=False,
    )

    class Meta:
        """Meta class for SafetyCaseSnapshotSerializer."""

        model = SafetyCaseSnapshotModel
        fields = "__all__"