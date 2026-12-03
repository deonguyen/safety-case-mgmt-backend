from django.db import models
from django.contrib.auth.models import User
from safety_case_mgmt_backend_app.models.gsn_element_model import GsnElementModel
from safety_case_mgmt_backend_app.models.safety_case_level_model import (
    SafetyCaseLevelModel,
)
from .base_model import AuditBaseModel


class SafetyCaseLayoutModel(AuditBaseModel):
    """Represents a category created by a user."""

    name = models.CharField(max_length=255, unique=True)
    layout = models.JSONField()
    user = models.ForeignKey(
        User,
        related_name="safety_case_layout_user_id_x_user_id",
        on_delete=models.DO_NOTHING,
        db_column="user_id",
    )
   
    def __str__(self):
        return self.name

    class Meta:
        db_table = "safety_case_layout"
        verbose_name_plural = "Safety Case Layouts"
        verbose_name = "Safety Case Layout"
