from django.db import models
from .base_model import AuditBaseModel


class SafetyCaseLevelModel(AuditBaseModel):
    """Represents a safety case level created by a user."""

    code = models.CharField(max_length=255, unique=True)
    description = models.TextField(blank=True)
    name = models.CharField(max_length=255)

    def __str__(self):
        return self.code

    class Meta:
        db_table = "safety_case_level"
        verbose_name_plural = "Safety Case Levels"
        verbose_name = "Safety Case Level"
