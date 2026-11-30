from django.db import models
from .iso26262 import SafetyCase, WorkProduct, ASILChoice


class GSNModule(models.Model):
    """
    GSN v3 Module: Encapsulates a structured argument or sub-argument.
    """
    safety_case = models.ForeignKey(SafetyCase, on_delete=models.CASCADE, related_name='gsn_modules')
    identifier = models.CharField(max_length=100, help_text="Module ID (e.g., M_TOP, M_HAZARD_MITIGATION)")
    name = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    version = models.CharField(max_length=50, default="1.0")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ('safety_case', 'identifier')

    def __str__(self):
        return f"Module [{self.identifier}] {self.name}"


class GSNBaseElement(models.Model):
    """
    Abstract base model for all GSN Standard v3 core elements.
    """
    identifier = models.CharField(max_length=100, help_text="e.g., G1, S1, Sn1, C1, A1, J1")
    statement = models.TextField(help_text="Detailed statement, claim, or rationale")
    is_undeveloped = models.BooleanField(
        default=False,
        help_text="GSN undeveloped decorator (hollow diamond), indicating further elaboration is needed"
    )
    is_uninstantiated = models.BooleanField(
        default=False,
        help_text="GSN uninstantiated decorator, indicating a reusable template element"
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True
        ordering = ['identifier']


class Context(GSNBaseElement):
    """GSN Context (C): Scoping statement or operational domain boundary."""
    module = models.ForeignKey(GSNModule, on_delete=models.CASCADE, related_name='contexts')

    def __str__(self):
        return f"[{self.identifier}] {self.statement[:60]}"


class Assumption(GSNBaseElement):
    """GSN Assumption (A): An unsubstantiated statement assumed to hold true."""
    module = models.ForeignKey(GSNModule, on_delete=models.CASCADE, related_name='assumptions')
    is_validated = models.BooleanField(default=False)

    def __str__(self):
        return f"[{self.identifier}] {self.statement[:60]}"


class Justification(GSNBaseElement):
    """GSN Justification (J): Rationale for why a claim or decomposition strategy was chosen."""
    module = models.ForeignKey(GSNModule, on_delete=models.CASCADE, related_name='justifications')
    standard_reference = models.CharField(max_length=255, blank=True, help_text="e.g. ISO 26262-8:2018 Clause 10.4.3")

    def __str__(self):
        return f"[{self.identifier}] {self.statement[:60]}"


class Solution(GSNBaseElement):
    """
    GSN Solution / Evidence (Sn): References an ISO 26262 work product or verified outcome.
    """
    module = models.ForeignKey(GSNModule, on_delete=models.CASCADE, related_name='solutions')
    work_product = models.ForeignKey(
        WorkProduct, on_delete=models.SET_NULL, null=True, blank=True, related_name='gsn_solutions'
    )
    evidence_summary = models.TextField(blank=True, help_text="Summary of verification/test outcome")

    def __str__(self):
        return f"[{self.identifier}] {self.statement[:60]}"


class Strategy(GSNBaseElement):
    """
    GSN Strategy (S): Rationale explaining the argument approach (e.g., decomposition by ASIL).
    """
    module = models.ForeignKey(GSNModule, on_delete=models.CASCADE, related_name='strategies')
    # GSN v3 InContextOf relationships
    contexts = models.ManyToManyField(Context, blank=True, related_name='in_context_of_strategies')
    assumptions = models.ManyToManyField(Assumption, blank=True, related_name='in_context_of_strategies')
    justifications = models.ManyToManyField(Justification, blank=True, related_name='in_context_of_strategies')

    def __str__(self):
        return f"[{self.identifier}] {self.statement[:60]}"


class Goal(GSNBaseElement):
    """
    GSN Goal (G): Claim made within the argument. Supports ISO 26262 Safety Goals and sub-claims.
    """
    module = models.ForeignKey(GSNModule, on_delete=models.CASCADE, related_name='goals')
    is_safety_goal = models.BooleanField(default=False, help_text="True if this is an ISO 26262 Safety Goal (SG)")
    asil = models.CharField(max_length=10, choices=ASILChoice.choices, default=ASILChoice.QM)
    requirement_reference = models.CharField(
        max_length=255, blank=True, help_text="Traceability link to FSR, TSR, SSR, or HSR ID"
    )
    # GSN v3 SupportedBy relationships
    sub_goals = models.ManyToManyField('self', symmetrical=False, blank=True, related_name='supported_parent_goals')
    strategies = models.ManyToManyField(Strategy, blank=True, related_name='supported_parent_goals')
    solutions = models.ManyToManyField(Solution, blank=True, related_name='supported_parent_goals')
    # GSN v3 InContextOf relationships
    contexts = models.ManyToManyField(Context, blank=True, related_name='in_context_of_goals')
    assumptions = models.ManyToManyField(Assumption, blank=True, related_name='in_context_of_goals')
    justifications = models.ManyToManyField(Justification, blank=True, related_name='in_context_of_goals')

    def __str__(self):
        return f"[{self.identifier}] {self.statement[:60]} ({self.asil})"


class AwayGoal(models.Model):
    """
    GSN v3 Modular Away Goal: References a Goal residing in another GSN Module.
    """
    source_module = models.ForeignKey(GSNModule, on_delete=models.CASCADE, related_name='outgoing_away_goals')
    target_module = models.ForeignKey(GSNModule, on_delete=models.CASCADE, related_name='referenced_by_away_goals')
    target_goal = models.ForeignKey(Goal, on_delete=models.CASCADE, related_name='away_goal_instances')
    parent_goal = models.ForeignKey(Goal, on_delete=models.CASCADE, null=True, blank=True, related_name='child_away_goals')
    parent_strategy = models.ForeignKey(Strategy, on_delete=models.CASCADE, null=True, blank=True, related_name='child_away_goals')

    def __str__(self):
        return f"AwayGoal -> {self.target_module.identifier}.{self.target_goal.identifier}"