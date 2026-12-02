from rest_framework import serializers

from safety_case_mgmt_backend_app.models.safety_case_model import SafetyCaseModel


class SafetyCaseSerializer(serializers.ModelSerializer):
    """Serializer for the SafetyCase model."""

    owner_id = serializers.ReadOnlyField(source="owner.id")
    owner_email = serializers.ReadOnlyField(source="owner.email")
    owner_firstname = serializers.ReadOnlyField(source="owner.first_name")
    owner_lastname = serializers.ReadOnlyField(source="owner.last_name")
    owner_username = serializers.ReadOnlyField(source="owner.username")

    level_id = serializers.ReadOnlyField(source="level.id")
    level_name = serializers.ReadOnlyField(source="level.name")
    level_code = serializers.ReadOnlyField(source="level.code")

    type_id = serializers.ReadOnlyField(source="type.id")
    type_name = serializers.ReadOnlyField(source="type.name")
    type_code = serializers.ReadOnlyField(source="type.code")

    class Meta:
        """Meta class for SafetyCaseSerializer."""

        model = SafetyCaseModel
        fields = "__all__"