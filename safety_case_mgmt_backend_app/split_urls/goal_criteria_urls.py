from rest_framework.routers import DefaultRouter

from safety_case_mgmt_backend_app.views.goal_criteria_view import (
    GoalCriteriaViewSet,
)

router = DefaultRouter()
router.register(
    r"goal-criteria", GoalCriteriaViewSet, basename="goal-criteria"
)

urlpatterns = router.urls