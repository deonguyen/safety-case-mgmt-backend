from django.db import models
from django.contrib.auth.models import User
from safety_case_mgmt_backend_app.models.project_model import ProjectModel
from safety_case_mgmt_backend_app.models.gsn_element_model import GsnElementModel
from safety_case_mgmt_backend_app.models.safety_case_level_model import (
    SafetyCaseLevelModel,
)
from .audit_base_model import AuditBaseModel


class SafetyCaseLayoutModel(AuditBaseModel):
    """Represents a category created by a user."""

    layout = models.JSONField()
    name = models.CharField(max_length=255, unique=True)
    project = models.ForeignKey(
        ProjectModel,
        related_name="safety_case_layout_project_id_x_project_id",
        on_delete=models.DO_NOTHING,
        db_column="project_id",
        null=True,
        blank=True,
    )
    user = models.ForeignKey(
        User,
        related_name="safety_case_layout_user_id_x_user_id",
        on_delete=models.DO_NOTHING,
        db_column="user_id",
    )

    class Meta:
        db_table = "safety_case_layout"
        verbose_name_plural = "Safety Case Layouts"
        verbose_name = "Safety Case Layout"
