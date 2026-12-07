from django.db import models
from django.contrib.auth.models import User
from safety_case_mgmt_backend_app.models.gsn_element_model import GsnElementModel
from safety_case_mgmt_backend_app.models.project_model import ProjectModel
from safety_case_mgmt_backend_app.models.safety_case_level_model import (
    SafetyCaseLevelModel,
)
from safety_case_mgmt_backend_app.models.safety_case_status_model import (
    SafetyCaseStatusModel,
)
from .base_model import AuditBaseModel


class SafetyCaseSnapshotModel(AuditBaseModel):
    """Represents a snapshot of a safety case."""

    code = models.CharField(max_length=255, unique=True)
    level = models.ForeignKey(
        SafetyCaseLevelModel,
        related_name="safety_case_snapshot_level_id_x_level_id",
        on_delete=models.DO_NOTHING,
        db_column="level_id",
        null=True,
        blank=True,
    )
    name = models.CharField(max_length=255)
    owner = models.ForeignKey(
        User,
        related_name="safety_case_snapshot_owner_id_x_user_id",
        on_delete=models.DO_NOTHING,
        db_column="owner_id",
        null=True,
        blank=True,
    )
    parent = models.ForeignKey(
        "self",
        related_name="safety_case_snapshot_parent_id_x_parent_id",
        on_delete=models.DO_NOTHING,
        db_column="parent_id",
        null=True,
        blank=True,
    )
    statement = models.TextField(blank=True)
    status = models.ForeignKey(
        SafetyCaseStatusModel,
        related_name="safety_case_snapshot_status_id_x_status_id",
        on_delete=models.DO_NOTHING,
        db_column="status_id",
        null=True,
        blank=True,
    )
    type = models.ForeignKey(
        GsnElementModel,
        related_name="safety_case_snapshot_type_id_x_type_id",
        on_delete=models.DO_NOTHING,
        db_column="type_id",
        null=True,
        blank=True,
    )
    version = models.CharField(max_length=255, blank=True, null=True)

    class Meta:
        db_table = "safety_case_snapshot"
        verbose_name_plural = "Safety Case Snapshots"
        verbose_name = "Safety Case Snapshot"
