from django.db import models
from .base_model import AuditBaseModel


class SafetyCaseTypeModel(AuditBaseModel):
    """Represents a safety case type created by a user."""

    code = models.CharField(max_length=255, unique=True)
    description = models.TextField(blank=True)
    name = models.CharField(max_length=255)

    def __str__(self):
        return self.code

    class Meta:
        db_table = "safety_case_type"
        verbose_name_plural = "Safety Case Types"
        verbose_name = "Safety Case Type"
