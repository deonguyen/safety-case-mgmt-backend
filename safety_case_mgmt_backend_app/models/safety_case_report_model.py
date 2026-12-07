from django.db import models
from django.contrib.auth.models import User
from safety_case_mgmt_backend_app.models.gsn_element_model import GsnElementModel
from safety_case_mgmt_backend_app.models.safety_case_level_model import (
    SafetyCaseLevelModel,
)
from .base_model import AuditBaseModel


class SafetyCaseReportModel(AuditBaseModel):
    """Represents a report for a safety case."""

    class Meta:
        db_table = "safety_case_report"
        verbose_name_plural = "Safety Case Reports"
        verbose_name = "Safety Case Report"
