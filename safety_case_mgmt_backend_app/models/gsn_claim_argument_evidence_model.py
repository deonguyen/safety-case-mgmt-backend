from django.db import models

from .base_model import AuditBaseModel


class GsnClaimArgumentEvidenceModel(AuditBaseModel):
    """Represents a category created by a user."""

    type = models.CharField(max_length=255, unique=True)
    shape = models.CharField(max_length=255)
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.type

    class Meta:
        db_table = "gsn_relationship"
        verbose_name_plural = "GSN Relationships"
        verbose_name = "GSN Relationship"
