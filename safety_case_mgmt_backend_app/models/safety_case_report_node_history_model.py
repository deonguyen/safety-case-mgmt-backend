from django.db import models
from safety_case_mgmt_backend_app.models.project_model import ProjectModel
from safety_case_mgmt_backend_app.models.safety_case_model import SafetyCaseModel
from safety_case_mgmt_backend_app.models.safety_case_report_model import (
    SafetyCaseReportModel,
)
from safety_case_mgmt_backend_app.models.safety_case_report_model import (
    SafetyCaseReportModel,
)
from safety_case_mgmt_backend_app.models.safety_case_report_node_model import (
    SafetyCaseReportNodeModel,
)
from .audit_base_model import AuditBaseModel


class SafetyCaseReportNodeHistoryModel(AuditBaseModel):
    """Represents a report for a safety case."""

    new_statement = models.TextField()
    old_statement = models.TextField()
    project = models.ForeignKey(
        ProjectModel,
        related_name="safety_case_report_node_history_project_id_x_project_id",
        on_delete=models.DO_NOTHING,
        db_column="project_id",
    )
    safety_case = models.ForeignKey(
        SafetyCaseModel,
        related_name="safety_case_report_node_history_safety_case_id_x_safety_case_id",
        on_delete=models.DO_NOTHING,
        db_column="safety_case_id",
    )
    safety_case_report = models.ForeignKey(
        SafetyCaseReportModel,
        related_name="safety_case_report_node_history_safety_case_report_id_x_safety_case_report_id",
        on_delete=models.DO_NOTHING,
        db_column="safety_case_report_id",
    )
    safety_case_report_node = models.ForeignKey(
        SafetyCaseReportNodeModel,
        related_name="safety_case_report_node_history_safety_case_report_node_id_x_safety_case_report_node_id",
        on_delete=models.DO_NOTHING,
        db_column="safety_case_report_node_id",
    )

    class Meta:
        db_table = "safety_case_report_node_history"
        verbose_name_plural = "Safety Case Report Node Histories"
        verbose_name = "Safety Case Report Node History"
