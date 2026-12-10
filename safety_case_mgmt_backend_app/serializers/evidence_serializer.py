from django.contrib.auth.models import User
from rest_framework import serializers

from safety_case_mgmt_backend_app.models.evidence_model import EvidenceModel
from safety_case_mgmt_backend_app.models.goal_criteria_model import (
    GoalCriteriaModel,
)
from safety_case_mgmt_backend_app.serializers.audit_base_serializer import (
    AuditBaseSerializer,
)


class EvidenceSerializer(AuditBaseSerializer):
    """Serializer for the Evidence model."""

    goal_criteria_id = serializers.PrimaryKeyRelatedField(
        queryset=GoalCriteriaModel.objects.all(),
        source="goal_criteria",
    )
    owner_id = serializers.PrimaryKeyRelatedField(
        queryset=User.objects.all(),
        source="owner",
        allow_null=True,
        required=False,
    )

    class Meta:
        model = EvidenceModel
        fields = "__all__"