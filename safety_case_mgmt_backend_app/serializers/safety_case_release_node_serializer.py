from safety_case_mgmt_backend_app.models.safety_case_release_node_model import (
    SafetyCaseReleaseNodeModel,
)
from safety_case_mgmt_backend_app.serializers.audit_base_serializer import (
    AuditBaseSerializer,
)
from rest_framework import serializers

class SafetyCaseReleaseNodeSerializer(AuditBaseSerializer):
    class Meta:
        model = SafetyCaseReleaseNodeModel
        fields = "__all__"