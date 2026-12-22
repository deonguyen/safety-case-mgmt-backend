from rest_framework.routers import DefaultRouter

from safety_case_mgmt_backend_app.views.safety_case_report_node_view import (
    SafetyCaseReportNodeViewSet,
)

router = DefaultRouter()
router.register(
    r"safetycasereportnodes",
    SafetyCaseReportNodeViewSet,
    basename="safetycasereportnodes",
)

urlpatterns = router.urls