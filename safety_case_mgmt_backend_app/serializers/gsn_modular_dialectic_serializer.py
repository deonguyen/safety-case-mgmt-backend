from rest_framework import serializers

from safety_case_mgmt_backend_app.models.gsn_modular_dialectic_model import (
    GsnModularDialecticModel,
)


class GsnModularDialecticSerializer(serializers.ModelSerializer):
    """Serializer for the GsnModularDialectic model."""

    class Meta:
        """Meta class for GsnModularDialecticSerializer."""

        model = GsnModularDialecticModel
        fields = "__all__"
