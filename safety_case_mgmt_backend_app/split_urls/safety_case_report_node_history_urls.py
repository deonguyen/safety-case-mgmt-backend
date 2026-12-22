from django.urls import include, path
from rest_framework.routers import DefaultRouter
from safety_case_mgmt_backend_app.views.safety_case_report_node_history_view import (
    SafetyCaseReportNodeHistoryViewSet,
)

router = DefaultRouter()
router.register(
    r"safety-case-report-node-histories",
    SafetyCaseReportNodeHistoryViewSet,
    basename="safety-case-report-node-history",
)

urlpatterns = [
    path("", include(router.urls)),
]