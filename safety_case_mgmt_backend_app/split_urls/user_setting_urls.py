from rest_framework.routers import DefaultRouter
from safety_case_mgmt_backend_app.views.user_setting_view import UserSettingViewSet

router = DefaultRouter()
router.register(r"usersettings", UserSettingViewSet, basename="usersettings")

urlpatterns = router.urls