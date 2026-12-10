from django.db import models
from django.contrib.auth.models import User
from safety_case_mgmt_backend_app.models.project_model import ProjectModel
from safety_case_mgmt_backend_app.models.gsn_element_model import GsnElementModel
from safety_case_mgmt_backend_app.models.safety_case_level_model import (
    SafetyCaseLevelModel,
)
from .audit_base_model import AuditBaseModel


class SafetyCaseActivityLogModel(AuditBaseModel):
    """Represents an activity log for a safety case."""

    project = models.ForeignKey(
        ProjectModel,
        related_name="safety_case_activity_log_project_id_x_project_id",
        on_delete=models.DO_NOTHING,
        db_column="project_id",
        null=True,
        blank=True,
    )

    class Meta:
        db_table = "safety_case_activity_log"
        verbose_name_plural = "Safety Case Activity Logs"
        verbose_name = "Safety Case Activity Log"
