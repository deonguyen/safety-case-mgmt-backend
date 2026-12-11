from safety_case_mgmt_backend_app.models.gsn_decorator_modifier_model import (
    GsnDecoratorModifierModel,
)
from safety_case_mgmt_backend_app.serializers.audit_base_serializer import (
    AuditBaseSerializer,
)
from rest_framework import serializers

class GsnDecoratorModifierSerializer(AuditBaseSerializer):
    """Serializer for the GsnDecoratorModifier model."""

    class Meta:
        """Meta class for GsnDecoratorModifierSerializer."""

        model = GsnDecoratorModifierModel
        fields = "__all__"