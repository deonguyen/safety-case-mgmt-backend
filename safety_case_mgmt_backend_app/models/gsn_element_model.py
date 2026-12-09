from django.db import models

from .audit_base_model import AuditBaseModel


class GsnElementModel(AuditBaseModel):
    """Represents a category created by a user."""

    type = models.CharField(max_length=255, unique=True)
    shape = models.CharField(max_length=255)
    description = models.TextField()

    class Meta:
        db_table = "gsn_element"
        verbose_name_plural = "GSN Elements"
        verbose_name = "GSN Element"
