from django.contrib.auth.models import User
from rest_framework import serializers

from safety_case_mgmt_backend_app.models.audit_base_model import AuditBaseModel


class AuditBaseSerializer(serializers.ModelSerializer):
    """
    Base serializer for models inheriting from AuditBaseModel.
    Provides audit field mappings and automatic user attribution.
    """

    created_by_id = serializers.PrimaryKeyRelatedField(
        queryset=User.objects.all(),
        source="created_by",
        required=False,
        allow_null=True,
    )
    modified_by_id = serializers.PrimaryKeyRelatedField(
        queryset=User.objects.all(),
        source="modified_by",
        required=False,
        allow_null=True,
    )
    created_by_name = serializers.SerializerMethodField()
    modified_by_name = serializers.SerializerMethodField()

    class Meta:
        model = AuditBaseModel
        fields = "__all__"
        read_only_fields = [
            "created_time",
            "modified_time",
        ]

    def get_created_by_name(self, obj):
        """Return the creator's full name or fallback to username."""
        if obj.created_by:
            full_name = f"{obj.created_by.first_name or ''} {obj.created_by.last_name or ''}".strip()
            return full_name if full_name else obj.created_by.username
        return None

    def get_modified_by_name(self, obj):
        """Return the modifier's full name or fallback to username."""
        if obj.modified_by:
            full_name = f"{obj.modified_by.first_name or ''} {obj.modified_by.last_name or ''}".strip()
            return full_name if full_name else obj.modified_by.username
        return None

    def create(self, validated_data):
        """Set created_by and modified_by if request user is available."""
        request = self.context.get("request")
        if request and hasattr(request, "user") and request.user.is_authenticated:
            validated_data.setdefault("created_by", request.user)
            validated_data.setdefault("modified_by", request.user)
        return super().create(validated_data)

    def update(self, instance, validated_data):
        """Set modified_by if request user is available."""
        request = self.context.get("request")
        if request and hasattr(request, "user") and request.user.is_authenticated:
            validated_data["modified_by"] = request.user
        return super().update(instance, validated_data)