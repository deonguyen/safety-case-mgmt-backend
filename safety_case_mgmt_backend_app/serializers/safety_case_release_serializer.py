from safety_case_mgmt_backend_app.models.safety_case_release_model import (
    SafetyCaseReleaseModel,
)
from safety_case_mgmt_backend_app.serializers.audit_base_serializer import (
    AuditBaseSerializer,
)
from rest_framework import serializers

class SafetyCaseReleaseSerializer(AuditBaseSerializer):
    class Meta:
        model = SafetyCaseReleaseModel
        fields = "__all__"