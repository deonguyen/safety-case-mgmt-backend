from django.db import models

from .audit_base_model import AuditBaseModel


class GsnClaimArgumentEvidenceModel(AuditBaseModel):
    """Represents a category created by a user."""

    description = models.TextField(null=True)
    shape = models.CharField(max_length=255)
    type = models.CharField(max_length=255, unique=True)

    class Meta:
        db_table = "gsn_claim_argument_evidence"
        verbose_name_plural = "GSN Claim Argument Evidences"
        verbose_name = "GSN Claim Argument Evidence"
