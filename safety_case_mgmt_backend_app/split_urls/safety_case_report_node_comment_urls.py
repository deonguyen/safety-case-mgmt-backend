from rest_framework.routers import DefaultRouter

from safety_case_mgmt_backend_app.views.safety_case_report_node_comment_view import (
    SafetyCaseReportNodeCommentViewSet,
)

router = DefaultRouter()
router.register(r"safetycasereportnodecomments", SafetyCaseReportNodeCommentViewSet,basename="safetycasereportnodecomments")

urlpatterns = router.urls