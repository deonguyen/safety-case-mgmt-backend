from django.db import models
from safety_case_mgmt_backend_app.models.comment_type_model import CommentTypeModel
from safety_case_mgmt_backend_app.models.safety_case_model import SafetyCaseModel
from .base_model import AuditBaseModel


class SafetyCaseCommentModel(AuditBaseModel):
    """Represents a comment on a safety case."""

    comment = models.TextField()
    is_resolved = models.BooleanField(default=False)
    safety_case = models.ForeignKey(
        SafetyCaseModel,
        related_name="safety_case_comment_safety_case_id_x_safety_case_id",
        on_delete=models.DO_NOTHING,
        db_column="safety_case_id",
    )
    type = models.ForeignKey(
        CommentTypeModel,
        related_name="safety_case_comment_type_id_x_type_id",
        on_delete=models.DO_NOTHING,
        db_column="type_id",
    )

    def __str__(self):
        return self.comment

    class Meta:
        db_table = "safety_case_comment"
        verbose_name_plural = "Safety Case Comments"
        verbose_name = "Safety Case Comment"
