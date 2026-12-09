from django.db import models
from django.contrib.auth.models import User
from safety_case_mgmt_backend_app.models.project_model import ProjectModel
from safety_case_mgmt_backend_app.models.safety_case_report_status_model import SafetyCaseReportStatusModel
from .base_model import AuditBaseModel


class SafetyCaseReportModel(AuditBaseModel):
    """Represents a report for a safety case."""

    title = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    reporter = models.ForeignKey(
        User,
        related_name="safety_case_report_reporter_id_x_user_id",
        on_delete=models.DO_NOTHING,
        db_column="reporter_id",
        null=True,
        blank=True,
    )
    reviewer = models.ForeignKey(
        User,
        related_name="safety_case_report_reviewer_id_x_user_id",
        on_delete=models.DO_NOTHING,
        db_column="reviewer_id",
        null=True,
        blank=True,
    )
    project = models.ForeignKey(
        ProjectModel,
        related_name="safety_case_report_project_id_x_project_id",
        on_delete=models.DO_NOTHING,
        db_column="project_id",
        null=True,
        blank=True,
    )
    status = models.ForeignKey(
        SafetyCaseReportStatusModel,
        related_name="safety_case_report_status_id_x_status_id",
        on_delete=models.DO_NOTHING,
        db_column="status_id",
        null=True,
        blank=True,
    )
    version = models.CharField(max_length=50, blank=True)

    class Meta:
        db_table = "safety_case_report"
        verbose_name_plural = "Safety Case Reports"
        verbose_name = "Safety Case Report"
