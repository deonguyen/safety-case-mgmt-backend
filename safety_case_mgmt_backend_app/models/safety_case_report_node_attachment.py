from django.db import models
from safety_case_mgmt_backend_app.models.project_model import ProjectModel
from safety_case_mgmt_backend_app.models.safety_case_report_node_model import (
    SafetyCaseReportNodeModel,
)
from .audit_base_model import AuditBaseModel


class SafetyCaseReportNodeAttachmentModel(AuditBaseModel):
    """Represents a category created by a user."""

    project = models.ForeignKey(
        ProjectModel,
        related_name="safety_case_report_node_attachment_project_id_x_project_id",
        on_delete=models.DO_NOTHING,
        db_column="project_id",
    )
    safety_case_report_node = models.ForeignKey(
        SafetyCaseReportNodeModel,
        related_name="safety_case_report_node_attachment_safety_case_report_node_id_x_safety_case_report_node_id",
        on_delete=models.DO_NOTHING,
        db_column="safety_case_report_node_id",
    )
    link = models.TextField()

    class Meta:
        db_table = "safety_case_report_node_attachment"
        verbose_name = "Safety Case Report Node Attachment"
        verbose_name_plural = "Safety Case Report Node Attachments"
