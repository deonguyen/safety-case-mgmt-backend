from django.db import models
from django.contrib.auth.models import User
from safety_case_mgmt_backend_app.models.gsn_element_model import GsnElementModel
from safety_case_mgmt_backend_app.models.safety_case_level_model import (
    SafetyCaseLevelModel,
)
from safety_case_mgmt_backend_app.models.safety_case_model import SafetyCaseModel
from .base_model import AuditBaseModel


class SafetyCaseCommentSnapshotModel(AuditBaseModel):
    """Represents a comment on a safety case."""

    
    class Meta:
        db_table = "safety_case_comment_snapshot"
        verbose_name_plural = "Safety Case Comment Snapshots"
        verbose_name = "Safety Case Comment Snapshot"
