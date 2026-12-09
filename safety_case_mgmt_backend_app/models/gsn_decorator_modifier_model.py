from django.db import models

from .audit_base_model import AuditBaseModel


class GsnDecoratorModifierModel(AuditBaseModel):
    """Represents a category created by a user."""

    description = models.TextField(null=True)
    shape = models.CharField(max_length=255)
    type = models.CharField(max_length=255, unique=True)

    class Meta:
        db_table = "gsn_decorator_modifier"
        verbose_name_plural = "GSN Decorators and Modifiers"
        verbose_name = "GSN Decorator and Modifier"
