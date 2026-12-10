from django.db import models

from .audit_base_model import AuditBaseModel


class GsnModularDialecticModel(AuditBaseModel):
    """Represents a category created by a user."""

    description = models.TextField(null=True)
    shape = models.CharField(max_length=255)
    type = models.CharField(max_length=255, unique=True)

    class Meta:
        db_table = "gsn_modular_dialectic"
        verbose_name_plural = "GSN Modulars and Dialectics"
        verbose_name = "GSN Modular and Dialectic"
