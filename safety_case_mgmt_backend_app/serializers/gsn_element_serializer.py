from rest_framework import serializers

from safety_case_mgmt_backend_app.models.gsn_element_model import GsnElementModel


class GsnElementSerializer(serializers.ModelSerializer):
    """Serializer for the GsnElement model."""

    class Meta:
        """Meta class for GsnElementSerializer."""

        model = GsnElementModel
        fields = "__all__"
