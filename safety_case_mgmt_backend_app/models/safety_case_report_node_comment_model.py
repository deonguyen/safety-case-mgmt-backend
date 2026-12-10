from django.db import models
from safety_case_mgmt_backend_app.models.comment_type_model import CommentTypeModel
from safety_case_mgmt_backend_app.models.project_model import ProjectModel
from safety_case_mgmt_backend_app.models.safety_case_model import SafetyCaseModel
from safety_case_mgmt_backend_app.models.safety_case_report_node_model import SafetyCaseReportNodeModel
from .audit_base_model import AuditBaseModel


class SafetyCaseReportNodeCommentModel(AuditBaseModel):
    """Represents a comment on a safety case."""

    comment = models.TextField()
    is_resolved = models.BooleanField(default=False)
    project = models.ForeignKey(
        ProjectModel,
        related_name="safety_case_report_node_comment_project_id_x_project_id",
        on_delete=models.DO_NOTHING,
        db_column="project_id",
    )
    safety_case_report_node = models.ForeignKey(
        SafetyCaseReportNodeModel,
        related_name="safety_case_report_node_comment_safety_case_report_node_id_x_safety_case_report_node_id",
        on_delete=models.DO_NOTHING,
        db_column="safety_case_report_node_id",
    )
    type = models.ForeignKey(
        CommentTypeModel,
        related_name="safety_case_report_node_comment_type_id_x_type_id",
        on_delete=models.DO_NOTHING,
        db_column="type_id",
    )

    class Meta:
        db_table = "safety_case_report_node_comment"
        verbose_name_plural = "Safety Case Report Node Comments"
        verbose_name = "Safety Case Report Node Comment"
