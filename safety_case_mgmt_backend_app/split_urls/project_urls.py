from safety_case_mgmt_backend_app.views.project_view import ProjectViewSet
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register(r"projects", ProjectViewSet)
urlpatterns = router.urls
