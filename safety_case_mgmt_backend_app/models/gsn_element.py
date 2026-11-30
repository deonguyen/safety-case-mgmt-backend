from django.db import models

from safety_case_mgmt_backend_app.models.base_model import AuditBaseModel


class GsnElementModel(AuditBaseModel):
    """Represents a category created by a user."""

    type = models.CharField(max_length=255, unique=True)
    shape = models.CharField(max_length=255)
    description = models.TextField(blank=True, null=True)
    relationship = models.CharField(max_length=255, blank=True, null=True)
    element_decorator = models.CharField(max_length=255, blank=True, null=True)
    modular_and_pattern_element = models.CharField(max_length=255, blank=True, null=True)

    def __str__(self):
        return self.type

    class Meta:
        db_table = "gsn_element"
        verbose_name_plural = "Gsn Elements"
        verbose_name = "Gsn Element"
