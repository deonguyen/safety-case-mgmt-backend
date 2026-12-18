from django.db import models
from django.contrib.auth.models import User
from safety_case_mgmt_backend_app.models.gsn_element_model import GsnElementModel
from safety_case_mgmt_backend_app.models.project_model import ProjectModel
from safety_case_mgmt_backend_app.models.safety_case_level_model import (
    SafetyCaseLevelModel,
)
from safety_case_mgmt_backend_app.models.safety_case_model import SafetyCaseModel
from safety_case_mgmt_backend_app.models.safety_case_status_model import (
    SafetyCaseStatusModel,
)
from .audit_base_model import AuditBaseModel


class SafetyCaseAttachmentModel(AuditBaseModel):
    """Represents a category created by a user."""

    safety_case = models.ForeignKey(
        SafetyCaseModel,
        related_name="safety_case_attachment_safety_case_id_x_safety_case_id",
        on_delete=models.DO_NOTHING,
        db_column="safety_case_id",
    )
    link = models.TextField()

    class Meta:
        db_table = "safety_case_attachment"
        verbose_name = "Safety Case Attachment"
        verbose_name_plural = "Safety Case Attachments"
