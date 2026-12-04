from django.db import models
from django.contrib.auth.models import User


class AuditBaseModel(models.Model):
    """
    An abstract base class model that provides audit fields:
    created_by, created_time, modified_by, and modified_time.
    """

    created_by = models.ForeignKey(
        User,
        related_name="%(app_label)s_%(class)s_created",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        db_column="created_by",
        help_text="User who created the record.",
    )

    created_time = models.DateTimeField(
        auto_now_add=True,
        help_text="Timestamp when the record was created.",
    )

    modified_by = models.ForeignKey(
        User,
        related_name="%(app_label)s_%(class)s_modified",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        db_column="modified_by",
        help_text="User who last modified the record.",
    )

    modified_time = models.DateTimeField(
        auto_now=True,
        help_text="Timestamp when the record was last modified.",
    )

    class Meta:
        abstract = True
        ordering = ["-created_time"]
