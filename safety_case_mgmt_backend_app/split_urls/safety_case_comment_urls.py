from rest_framework.routers import DefaultRouter

from safety_case_mgmt_backend_app.views.safety_case_comment_view import (
    SafetyCaseCommentViewSet,
)

router = DefaultRouter()
router.register(r"safetycasecomments", SafetyCaseCommentViewSet, basename="safetycasecomment")

urlpatterns = router.urls