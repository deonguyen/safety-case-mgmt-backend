from rest_framework import viewsets
from safety_case_mgmt_backend_app.models.safety_case_report_status_model import (
    SafetyCaseReportStatusModel,
)
from safety_case_mgmt_backend_app.serializers.safety_case_report_status_serializer import (
    SafetyCaseReportStatusSerializer,
)


class SafetyCaseReportStatusViewSet(viewsets.ModelViewSet):
    queryset = SafetyCaseReportStatusModel.objects.all()
    serializer_class = SafetyCaseReportStatusSerializer