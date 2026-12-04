from rest_framework.routers import DefaultRouter

from safety_case_mgmt_backend_app.views.comment_type_view import CommentTypeViewSet

router = DefaultRouter()
router.register(
    r"comment-types", CommentTypeViewSet, basename="comment-type"
)

urlpatterns = router.urls