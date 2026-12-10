from rest_framework.routers import DefaultRouter

from safety_case_mgmt_backend_app.views.safety_case_report_node_map_view import (
    SafetyCaseReportNodeMapViewSet,
)

router = DefaultRouter()
router.register(r"safetycasereportnodemaps", SafetyCaseReportNodeMapViewSet)


urlpatterns = router.urls