from django.db import models
from django.contrib.auth.models import User
from safety_case_mgmt_backend_app.models.gsn_element_model import GsnElementModel
from safety_case_mgmt_backend_app.models.safety_case_level_model import (
    SafetyCaseLevelModel,
)
from .base_model import AuditBaseModel


class SafetyCaseSnapshotModel(AuditBaseModel):
    """Represents a snapshot of a safety case."""

    
    def __str__(self):
        return self.code

    class Meta:
        db_table = "safety_case_snapshot"
        verbose_name_plural = "Safety Case Snapshots"
        verbose_name = "Safety Case Snapshot"
