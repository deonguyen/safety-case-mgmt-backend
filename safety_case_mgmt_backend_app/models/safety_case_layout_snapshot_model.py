from django.db import models
from django.contrib.auth.models import User
from safety_case_mgmt_backend_app.models.gsn_element_model import GsnElementModel
from safety_case_mgmt_backend_app.models.safety_case_level_model import (
    SafetyCaseLevelModel,
)
from .base_model import AuditBaseModel


class SafetyCaseLayoutSnapshotModel(AuditBaseModel):
    """Represents a layout snapshot for a safety case."""

    

    def __str__(self):
        return self.name

    class Meta:
        db_table = "safety_case_layout_snapshot"
        verbose_name_plural = "Safety Case Layout Snapshots"
        verbose_name = "Safety Case Layout Snapshot"
