from django.db import models
from django.contrib.auth.models import User
from safety_case_mgmt_backend_app.models.project_model import ProjectModel
from safety_case_mgmt_backend_app.models.gsn_element_model import GsnElementModel
from safety_case_mgmt_backend_app.models.safety_case_level_model import (
    SafetyCaseLevelModel,
)
from safety_case_mgmt_backend_app.models.safety_case_model import SafetyCaseModel
from safety_case_mgmt_backend_app.models.safety_case_release_model import SafetyCaseReleaseModel
from safety_case_mgmt_backend_app.models.safety_case_release_model import SafetyCaseReleaseModel
from safety_case_mgmt_backend_app.models.safety_case_release_status_model import SafetyCaseReleaseStatusModel
from safety_case_mgmt_backend_app.models.safety_case_report_model import SafetyCaseReportModel
from safety_case_mgmt_backend_app.models.safety_case_report_node_model import SafetyCaseReportNodeModel
from .audit_base_model import AuditBaseModel


class SafetyCaseReleaseNodeModel(AuditBaseModel):
    """Represents a release for a safety case."""

    code = models.CharField(max_length=255, unique=True)
    level = models.ForeignKey(
        SafetyCaseLevelModel,
        related_name="safety_case_release_node_level_id_x_level_id",
        on_delete=models.DO_NOTHING,
        db_column="level_id",
    )
    name = models.CharField(max_length=255)
    owner = models.ForeignKey(
        User,
        related_name="safety_case_release_node_owner_id_x_user_id",
        on_delete=models.DO_NOTHING,
        db_column="owner_id",
    )
    parent = models.ForeignKey(
        "self",
        related_name="safety_case_release_node_parent_id_x_parent_id",
        on_delete=models.DO_NOTHING,
        db_column="parent_id",
        null=True,
        blank=True,
    )
    project = models.ForeignKey(
        ProjectModel,
        related_name="safety_case_release_node_project_id_x_project_id",
        on_delete=models.DO_NOTHING,
        db_column="project_id",
    )
    safety_case = models.ForeignKey(
        SafetyCaseModel,
        related_name="safety_case_release_node_safety_case_id_x_safety_case_id",
        on_delete=models.DO_NOTHING,
        db_column="safety_case_id",
    )
    safety_case_release = models.ForeignKey(
        SafetyCaseReleaseModel,
        related_name="safety_case_release_node_safety_case_release_id_x_safety_case_release_id",
        on_delete=models.DO_NOTHING,
        db_column="safety_case_release_id",
    )
    safety_case_report = models.ForeignKey(
        SafetyCaseReportModel,
        related_name="safety_case_release_node_safety_case_report_id_x_safety_case_report_id",
        on_delete=models.DO_NOTHING,
        db_column="safety_case_report_id",
    )
    safety_case_report_node = models.ForeignKey(
        SafetyCaseReportNodeModel,
        related_name="safety_case_release_node_safety_case_report_node_id_x_safety_case_report_node_id",
        on_delete=models.DO_NOTHING,
        db_column="safety_case_report_node_id",
    )
    statement = models.TextField()
    status = models.ForeignKey(
        SafetyCaseReleaseStatusModel,
        related_name="safety_case_release_node_status_id_x_status_id",
        on_delete=models.DO_NOTHING,
        db_column="status_id",
    )
    type = models.ForeignKey(
        GsnElementModel,
        related_name="safety_case_release_node_type_id_x_type_id",
        on_delete=models.DO_NOTHING,
        db_column="type_id",
    )
    version = models.CharField(max_length=255)

    class Meta:
        db_table = "safety_case_release_node"
        verbose_name = "Safety Case release Node"
        verbose_name_plural = "Safety Case release Nodes"
