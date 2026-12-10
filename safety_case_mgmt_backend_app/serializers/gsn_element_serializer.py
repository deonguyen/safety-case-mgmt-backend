from safety_case_mgmt_backend_app.models.gsn_element_model import GsnElementModel
from safety_case_mgmt_backend_app.serializers.audit_base_serializer import (
    AuditBaseSerializer,
)
from rest_framework import serializers

class GsnElementSerializer(AuditBaseSerializer):
    """Serializer for the GsnElement model."""

    class Meta:
        """Meta class for GsnElementSerializer."""

        model = GsnElementModel
        fields = "__all__"