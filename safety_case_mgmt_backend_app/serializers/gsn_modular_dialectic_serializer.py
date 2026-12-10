from safety_case_mgmt_backend_app.models.gsn_modular_dialectic_model import (
    GsnModularDialecticModel,
)
from safety_case_mgmt_backend_app.serializers.audit_base_serializer import (
    AuditBaseSerializer,
)


class GsnModularDialecticSerializer(AuditBaseSerializer):
    """Serializer for the GsnModularDialectic model."""

    class Meta:
        """Meta class for GsnModularDialecticSerializer."""

        model = GsnModularDialecticModel
        fields = "__all__"