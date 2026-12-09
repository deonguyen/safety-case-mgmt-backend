from django.db import models

from .audit_base_model import AuditBaseModel


class CommentTypeModel(AuditBaseModel):
    """Represents a type of comment that can be associated with a safety case comment."""

    code = models.CharField(max_length=255, unique=True)
    description = models.TextField(null=True)
    name = models.CharField(max_length=255)

    class Meta:
        db_table = "comment_type"
        verbose_name_plural = "Comment Types"
        verbose_name = "Comment Type"
