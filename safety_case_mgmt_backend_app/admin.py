from django.contrib import admin
from .models import (
    SafetyCase,
    WorkProduct,
    ConfirmationMeasure,
    GSNModule,
    Goal,
    Strategy,
    Solution,
    Context,
    Assumption,
    Justification,
    AwayGoal,
)


@admin.register(SafetyCase)
class SafetyCaseAdmin(admin.ModelAdmin):
    list_display = ('title', 'target_highest_asil', 'version', 'status', 'updated_at')
    list_filter = ('target_highest_asil', 'status')
    search_fields = ('title', 'item_definition')


@admin.register(WorkProduct)
class WorkProductAdmin(admin.ModelAdmin):
    list_display = ('identifier', 'title', 'safety_case', 'lifecycle_phase', 'wp_type', 'version', 'status')
    list_filter = ('lifecycle_phase', 'wp_type', 'status')
    search_fields = ('identifier', 'title', 'document_reference')


@admin.register(ConfirmationMeasure)
class ConfirmationMeasureAdmin(admin.ModelAdmin):
    list_display = ('safety_case', 'measure_type', 'required_independence', 'assessor', 'result', 'performed_at')
    list_filter = ('measure_type', 'required_independence', 'result')


@admin.register(GSNModule)
class GSNModuleAdmin(admin.ModelAdmin):
    list_display = ('identifier', 'name', 'safety_case', 'version')
    search_fields = ('identifier', 'name')


@admin.register(Goal)
class GoalAdmin(admin.ModelAdmin):
    list_display = ('identifier', 'module', 'is_safety_goal', 'asil', 'is_undeveloped', 'is_uninstantiated')
    list_filter = ('is_safety_goal', 'asil', 'is_undeveloped', 'is_uninstantiated')
    search_fields = ('identifier', 'statement', 'requirement_reference')
    filter_horizontal = ('sub_goals', 'strategies', 'solutions', 'contexts', 'assumptions', 'justifications')


@admin.register(Strategy)
class StrategyAdmin(admin.ModelAdmin):
    list_display = ('identifier', 'module', 'is_undeveloped', 'is_uninstantiated')
    filter_horizontal = ('contexts', 'assumptions', 'justifications')
    search_fields = ('identifier', 'statement')


@admin.register(Solution)
class SolutionAdmin(admin.ModelAdmin):
    list_display = ('identifier', 'module', 'work_product', 'is_undeveloped')
    search_fields = ('identifier', 'statement')


admin.site.register([Context, Assumption, Justification, AwayGoal])
