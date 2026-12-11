from django.db import models
from safety_case_mgmt_backend_app.models.project_model import ProjectModel
from safety_case_mgmt_backend_app.models.safety_case_report_model import SafetyCaseReportModel
from .audit_base_model import AuditBaseModel


class SafetyCaseReleaseModel(AuditBaseModel):
    """Represents a report for a safety case."""

    description = models.TextField(null=True)
    project = models.ForeignKey(
        ProjectModel,
        related_name="safety_case_release_project_id_x_project_id",
        on_delete=models.DO_NOTHING,
        db_column="project_id",
    )
    safety_case_report = models.ForeignKey(
        SafetyCaseReportModel,
        related_name="safety_case_release_safety_case_report_id_x_safety_case_report_id",
        on_delete=models.DO_NOTHING,
        db_column="safety_case_report_id",
    )
    title = models.CharField(max_length=255)
    version = models.CharField(max_length=50)

    class Meta:
        db_table = "safety_case_release"
        verbose_name_plural = "Safety Case Releases"
        verbose_name = "Safety Case Release"
