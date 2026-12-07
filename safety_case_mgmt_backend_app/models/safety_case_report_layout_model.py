from django.db import models
from django.contrib.auth.models import User
from safety_case_mgmt_backend_app.models.project_model import ProjectModel
from safety_case_mgmt_backend_app.models.gsn_element_model import GsnElementModel
from safety_case_mgmt_backend_app.models.safety_case_level_model import (
    SafetyCaseLevelModel,
)
from safety_case_mgmt_backend_app.models.safety_case_report_model import SafetyCaseReportModel
from .base_model import AuditBaseModel


class SafetyCaseReportLayoutModel(AuditBaseModel):
    """Represents a category created by a user."""

    layout = models.JSONField()
    project = models.ForeignKey(
        ProjectModel,
        related_name="safety_case_report_layout_project_id_x_project_id",
        on_delete=models.DO_NOTHING,
        db_column="project_id",
        null=True,
        blank=True,
    )
    user = models.ForeignKey(
        User,
        related_name="safety_case_report_layout_user_id_x_user_id",
        on_delete=models.DO_NOTHING,
        db_column="user_id",
    )
    safety_case_report = models.ForeignKey(
        SafetyCaseReportModel,
        related_name="safety_case_report_layout_safety_case_report_id_x_safety_case_report_id",
        on_delete=models.DO_NOTHING,
        db_column="safety_case_report_id",
    )

    class Meta:
        db_table = "safety_case_report_layout"
        verbose_name_plural = "Safety Case Report Layouts"
        verbose_name = "Safety Case Report Layout"
