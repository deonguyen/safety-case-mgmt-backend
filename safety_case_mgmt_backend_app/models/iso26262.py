from django.db import models


class ASILChoice(models.TextChoices):
    QM = 'QM', 'Quality Management'
    ASIL_A = 'ASIL_A', 'ASIL A'
    ASIL_B = 'ASIL_B', 'ASIL B'
    ASIL_C = 'ASIL_C', 'ASIL C'
    ASIL_D = 'ASIL_D', 'ASIL D'


class LifecyclePhase(models.TextChoices):
    PART_3_CONCEPT = 'PART_3_CONCEPT', 'ISO 26262-3: Concept Phase'
    PART_4_SYSTEM = 'PART_4_SYSTEM', 'ISO 26262-4: System Level Development'
    PART_5_HARDWARE = 'PART_5_HARDWARE', 'ISO 26262-5: Hardware Level Development'
    PART_6_SOFTWARE = 'PART_6_SOFTWARE', 'ISO 26262-6: Software Level Development'
    PART_7_OPERATION = 'PART_7_OPERATION', 'ISO 26262-7: Production, Operation & Service'
    PART_8_SUPPORTING = 'PART_8_SUPPORTING', 'ISO 26262-8: Supporting Processes'
    PART_9_ANALYSIS = 'PART_9_ANALYSIS', 'ISO 26262-9: Safety Analyses (DFA, FMEA, FTA)'


class WorkProductType(models.TextChoices):
    ITEM_DEFINITION = 'ITEM_DEFINITION', 'Item Definition'
    HARA = 'HARA', 'Hazard Analysis & Risk Assessment (HARA)'
    SAFETY_PLAN = 'SAFETY_PLAN', 'Safety Plan'
    FUNCTIONAL_SAFETY_CONCEPT = 'FUNCTIONAL_SAFETY_CONCEPT', 'Functional Safety Concept (FSC)'
    TECHNICAL_SAFETY_CONCEPT = 'TECHNICAL_SAFETY_CONCEPT', 'Technical Safety Concept (TSC)'
    FSR = 'FSR', 'Functional Safety Requirement (FSR)'
    TSR = 'TSR', 'Technical Safety Requirement (TSR)'
    SSR = 'SSR', 'Software Safety Requirement (SSR)'
    HSR = 'HSR', 'Hardware Safety Requirement (HSR)'
    FMEDA = 'FMEDA', 'FMEDA Report'
    FTA = 'FTA', 'Fault Tree Analysis (FTA)'
    DFA = 'DFA', 'Dependent Failures Analysis (DFA)'
    VERIFICATION_REPORT = 'VERIFICATION_REPORT', 'Verification/Test Report'
    SAFETY_MANUAL = 'SAFETY_MANUAL', 'Safety Manual (SEooC)'
    OTHER = 'OTHER', 'Other Supporting Work Product'


class SafetyCaseStatus(models.TextChoices):
    DRAFT = 'DRAFT', 'Draft'
    IN_REVIEW = 'IN_REVIEW', 'In Review'
    ACCEPTED = 'ACCEPTED', 'Accepted'
    REJECTED = 'REJECTED', 'Rejected'
    SUPERSEDED = 'SUPERSEDED', 'Superseded'


class ConfirmationMeasureType(models.TextChoices):
    CONFIRMATION_REVIEW = 'CONFIRMATION_REVIEW', 'Confirmation Review'
    SAFETY_AUDIT = 'SAFETY_AUDIT', 'Safety Audit'
    SAFETY_ASSESSMENT = 'SAFETY_ASSESSMENT', 'Safety Assessment'


class IndependenceLevel(models.TextChoices):
    I0 = 'I0', 'I0 - Different person'
    I1 = 'I1', 'I1 - Independent person'
    I2 = 'I2', 'I2 - Independent team/department'
    I3 = 'I3', 'I3 - Independent organization'


class SafetyCase(models.Model):
    """
    Represents the overarching ISO 26262-8 Clause 10 Safety Case.
    """
    title = models.CharField(max_length=255)
    item_definition = models.TextField(help_text="Definition of the item under evaluation per ISO 26262-3 Clause 5")
    target_highest_asil = models.CharField(max_length=10, choices=ASILChoice.choices, default=ASILChoice.QM)
    version = models.CharField(max_length=50, default="1.0.0")
    status = models.CharField(max_length=20, choices=SafetyCaseStatus.choices, default=SafetyCaseStatus.DRAFT)
    safety_plan_reference = models.CharField(max_length=255, blank=True, help_text="Reference to the Safety Plan")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-updated_at']

    def __str__(self):
        return f"{self.title} (v{self.version}) [{self.target_highest_asil}]"


class WorkProduct(models.Model):
    """
    ISO 26262 work products serving as factual evidence for safety arguments.
    """
    safety_case = models.ForeignKey(SafetyCase, on_delete=models.CASCADE, related_name='work_products')
    identifier = models.CharField(max_length=100, help_text="Work Product ID (e.g. WP-03-HARA-01)")
    title = models.CharField(max_length=255)
    lifecycle_phase = models.CharField(max_length=30, choices=LifecyclePhase.choices)
    wp_type = models.CharField(max_length=35, choices=WorkProductType.choices)
    document_reference = models.CharField(max_length=500, help_text="URL, document ID, or repository link")
    version = models.CharField(max_length=50, default="1.0")
    status = models.CharField(max_length=50, default="Approved")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ('safety_case', 'identifier')

    def __str__(self):
        return f"[{self.identifier}] {self.title} (v{self.version})"


class ConfirmationMeasure(models.Model):
    """
    ISO 26262-8 Clause 9 Confirmation Measures (Reviews, Audits, Assessments).
    """
    safety_case = models.ForeignKey(SafetyCase, on_delete=models.CASCADE, related_name='confirmation_measures')
    measure_type = models.CharField(max_length=30, choices=ConfirmationMeasureType.choices)
    work_product = models.ForeignKey(WorkProduct, on_delete=models.SET_NULL, null=True, blank=True, related_name='confirmation_measures')
    required_independence = models.CharField(max_length=5, choices=IndependenceLevel.choices)
    assessor = models.CharField(max_length=255)
    result = models.CharField(max_length=50, choices=[('PENDING', 'Pending'), ('PASSED', 'Passed'), ('CONDITIONALLY_PASSED', 'Conditionally Passed'), ('FAILED', 'Failed')], default='PENDING')
    report_reference = models.CharField(max_length=500, blank=True)
    performed_at = models.DateField(null=True, blank=True)

    def __str__(self):
        return f"[{self.get_measure_type_display()}] {self.required_independence} - {self.result}"