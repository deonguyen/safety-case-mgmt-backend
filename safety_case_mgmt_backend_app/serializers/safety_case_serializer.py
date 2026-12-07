from rest_framework import serializers

from safety_case_mgmt_backend_app.models.gsn_element_model import GsnElementModel
from safety_case_mgmt_backend_app.models.project_model import ProjectModel
from safety_case_mgmt_backend_app.models.safety_case_level_model import (
    SafetyCaseLevelModel,
)
from safety_case_mgmt_backend_app.models.safety_case_status_model import (
    SafetyCaseStatusModel,
)
from safety_case_mgmt_backend_app.models.safety_case_model import SafetyCaseModel
from safety_case_mgmt_backend_app.services.azure_auth_middleware import User


class SafetyCaseSerializer(serializers.ModelSerializer):
    """Serializer for the SafetyCase model."""

    owner_id = serializers.PrimaryKeyRelatedField(
        queryset=User.objects.all(), source="owner"
    )

    # owner_id = serializers.ReadOnlyField(source="owner.id")
    # owner_email = serializers.ReadOnlyField(source="owner.email")
    # owner_firstname = serializers.ReadOnlyField(source="owner.first_name")
    # owner_lastname = serializers.ReadOnlyField(source="owner.last_name")
    # owner_username = serializers.ReadOnlyField(source="owner.username")

    level_id = serializers.PrimaryKeyRelatedField(
        queryset=SafetyCaseLevelModel.objects.all(), source="level"
    )

    # level_id = serializers.ReadOnlyField(source="level.id")
    # level_name = serializers.ReadOnlyField(source="level.name")
    # level_code = serializers.ReadOnlyField(source="level.code")
    type_id = serializers.PrimaryKeyRelatedField(
        queryset=GsnElementModel.objects.all(), source="type"
    )

    # type_id = serializers.ReadOnlyField(source="type.id")
    # type_name = serializers.ReadOnlyField(source="type.name")
    # type_code = serializers.ReadOnlyField(source="type.code")

    parent_id = serializers.PrimaryKeyRelatedField(
        queryset=SafetyCaseModel.objects.all(),
        source="parent",
        allow_null=True,
        required=False,
    )

    project_id = serializers.PrimaryKeyRelatedField(
        queryset=ProjectModel.objects.all(), source="project"
    )

    # parent_id = serializers.ReadOnlyField(source="parent.id")
    # parent_name = serializers.ReadOnlyField(source="parent.name")
    # parent_code = serializers.ReadOnlyField(source="parent.code")

    status_id = serializers.PrimaryKeyRelatedField(
        queryset=SafetyCaseStatusModel.objects.all(),
        source="status",
        allow_null=True,
        required=False,
    )
    status_code = serializers.ReadOnlyField(source="status.code")

    class Meta:
        """Meta class for SafetyCaseSerializer."""

        model = SafetyCaseModel
        fields = "__all__"
