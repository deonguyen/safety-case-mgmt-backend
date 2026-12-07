from django.db import models
from django.contrib.auth.models import User
from safety_case_mgmt_backend_app.models.project_model import ProjectModel
from safety_case_mgmt_backend_app.models.gsn_element_model import GsnElementModel
from safety_case_mgmt_backend_app.models.safety_case_level_model import (
    SafetyCaseLevelModel,
)
from safety_case_mgmt_backend_app.models.safety_case_snapshot_model import (
    SafetyCaseSnapshotModel,
)
from .base_model import AuditBaseModel


class SafetyCaseLayoutSnapshotModel(AuditBaseModel):
    """Represents a layout snapshot for a safety case."""

    layout = models.JSONField()
    name = models.CharField(max_length=255, unique=True)
    project = models.ForeignKey(
        ProjectModel,
        related_name="safety_case_layout_snapshot_project_id_x_project_id",
        on_delete=models.DO_NOTHING,
        db_column="project_id",
        null=True,
        blank=True,
    )
    user = models.ForeignKey(
        User,
        related_name="safety_case_layout_snapshot_user_id_x_user_id",
        on_delete=models.DO_NOTHING,
        db_column="user_id",
    )
    safety_case_snapshot = models.ForeignKey(
        SafetyCaseSnapshotModel,
        related_name="safety_case_layout_snapshot_safety_case_snapshot_id_x_safety_case_snapshot_id",
        on_delete=models.DO_NOTHING,
        db_column="safety_case_snapshot_id",
    )

    class Meta:
        db_table = "safety_case_layout_snapshot"
        verbose_name_plural = "Safety Case Layout Snapshots"
        verbose_name = "Safety Case Layout Snapshot"
