from django.db import models
from django.contrib.auth.models import User
from safety_case_mgmt_backend_app.models.gsn_element_model import GsnElementModel
from safety_case_mgmt_backend_app.models.safety_case_level_model import (
    SafetyCaseLevelModel,
)
from safety_case_mgmt_backend_app.models.safety_case_model import SafetyCaseModel
from .base_model import AuditBaseModel


class SafetyCaseCommentModel(AuditBaseModel):
    """Represents a comment on a safety case."""

    safety_case = models.ForeignKey(
        SafetyCaseModel,
        related_name="safety_case_comment_safety_case_id_x_safety_case_id",
        on_delete=models.DO_NOTHING,
        db_column="safety_case_id",
    )
    comment = models.TextField()

    def __str__(self):
        return self.comment

    class Meta:
        db_table = "safety_case_comment"
        verbose_name_plural = "Safety Case Comments"
        verbose_name = "Safety Case Comment"
