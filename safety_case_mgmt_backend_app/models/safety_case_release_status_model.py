from django.db import models

from .audit_base_model import AuditBaseModel


class SafetyCaseReleaseStatusModel(AuditBaseModel):
    """Represents a category created by a user."""

    code = models.CharField(max_length=255, unique=True)
    description = models.TextField(null=True)
    name = models.CharField(max_length=255)
    
    class Meta:
        db_table = "safety_case_release_status"
        verbose_name_plural = "Safety Case Release Statuses"
        verbose_name = "Safety Case Release Status"
