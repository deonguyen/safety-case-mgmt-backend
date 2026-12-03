from django.db import models
from django.contrib.auth.models import User
from safety_case_mgmt_backend_app.models.gsn_element_model import GsnElementModel
from safety_case_mgmt_backend_app.models.safety_case_level_model import (
    SafetyCaseLevelModel,
)
from safety_case_mgmt_backend_app.models.safety_case_model import SafetyCaseModel
from .base_model import AuditBaseModel


class GoalCriteriaModel(AuditBaseModel):
    """Represents a category created by a user."""

    criteria = models.TextField()
    owner = models.ForeignKey(
        User,
        related_name="safety_case_owner_id_x_user_id",
        on_delete=models.DO_NOTHING,
        db_column="owner_id",
        null=True,
        blank=True,
    )
    safety_case = models.ForeignKey(
        SafetyCaseModel,
        related_name="safety_case_comment_safety_case_id_x_safety_case_id",
        on_delete=models.DO_NOTHING,
        db_column="safety_case_id",
    )

    def __str__(self):
        return self.code

    class Meta:
        db_table = "safety_case"
        verbose_name_plural = "Safety Cases"
        verbose_name = "Safety Case"
