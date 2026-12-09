from django.contrib.auth.models import User
from django.db import models
from .audit_base_model import AuditBaseModel


class ProjectModel(AuditBaseModel):
    """Represents a project created by a user."""

    code = models.CharField(max_length=255, unique=True)
    description = models.TextField(null=True)
    name = models.CharField(max_length=255)
    owner = models.ForeignKey(
        User,
        related_name="project_owner_id_x_user_id",
        on_delete=models.DO_NOTHING,
        db_column="owner_id",
    )

    class Meta:
        db_table = "project"
        verbose_name_plural = "Projects"
        verbose_name = "Project"
