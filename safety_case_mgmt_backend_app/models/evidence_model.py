from django.db import models
from django.contrib.auth.models import User
from safety_case_mgmt_backend_app.models.goal_criteria_model import GoalCriteriaModel
from safety_case_mgmt_backend_app.models.gsn_element_model import GsnElementModel
from safety_case_mgmt_backend_app.models.safety_case_level_model import (
    SafetyCaseLevelModel,
)
from .base_model import AuditBaseModel


class EvidenceModel(AuditBaseModel):
    """Represents a category created by a user."""

    artifact_link = models.TextField(blank=True, null=True)
    artifact_name = models.TextField(blank=True, null=True)
    goal_criteria = models.ForeignKey(
        GoalCriteriaModel,
        related_name="evidence_goal_criteria_id_x_goal_criteria_id",
        on_delete=models.DO_NOTHING,
        db_column="goal_criteria_id",
    )
    owner = models.ForeignKey(
        User,
        related_name="evidence_owner_id_x_user_id",
        on_delete=models.DO_NOTHING,
        db_column="owner_id",
        null=True,
        blank=True,
    )
    version = models.CharField(max_length=255, blank=True, null=True)

    class Meta:
        db_table = "safety_case"
        verbose_name_plural = "Safety Cases"
        verbose_name = "Safety Case"
