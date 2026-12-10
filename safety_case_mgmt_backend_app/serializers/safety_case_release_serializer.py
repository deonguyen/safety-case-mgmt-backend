from safety_case_mgmt_backend_app.models.safety_case_release_model import (
    SafetyCaseReleaseModel,
)
from safety_case_mgmt_backend_app.serializers.audit_base_serializer import (
    AuditBaseSerializer,
)


class SafetyCaseReleaseSerializer(AuditBaseSerializer):
    """Serializer for the SafetyCaseRelease model."""

    class Meta:
        """Meta class for SafetyCaseReleaseSerializer."""

        model = SafetyCaseReleaseModel
        fields = "__all__"