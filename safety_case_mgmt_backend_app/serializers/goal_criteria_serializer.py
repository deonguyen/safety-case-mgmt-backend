from django.contrib.auth.models import User
from rest_framework import serializers

from safety_case_mgmt_backend_app.models.goal_criteria_model import (
    GoalCriteriaModel,
)
from safety_case_mgmt_backend_app.models.safety_case_model import SafetyCaseModel
from safety_case_mgmt_backend_app.serializers.audit_base_serializer import (
    AuditBaseSerializer,
)


class GoalCriteriaSerializer(AuditBaseSerializer):
    """Serializer for the GoalCriteria model."""

    owner_id = serializers.PrimaryKeyRelatedField(
        queryset=User.objects.all(),
        source="owner",
        allow_null=True,
        required=False,
    )
    safety_case_id = serializers.PrimaryKeyRelatedField(
        queryset=SafetyCaseModel.objects.all(), source="safety_case"
    )

    class Meta:
        model = GoalCriteriaModel
        fields = "__all__"