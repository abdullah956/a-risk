from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator, MaxValueValidator
from risk_assessment.models import PrivacyRisk, DataType


class MitigationStrategy(models.Model):
    """Represents different mitigation strategies for privacy risks"""
    STRATEGY_TYPES = [
        ('anonymization', 'Data Anonymization'),
        ('encryption', 'Encryption'),
        ('access_control', 'Access Control'),
        ('consent_management', 'Consent Management'),
        ('data_minimization', 'Data Minimization'),
        ('pseudonymization', 'Pseudonymization'),
        ('differential_privacy', 'Differential Privacy'),
        ('secure_computation', 'Secure Multi-Party Computation'),
        ('federated_learning', 'Federated Learning'),
        ('data_retention', 'Data Retention Policy'),
        ('audit_logging', 'Audit Logging'),
        ('privacy_by_design', 'Privacy by Design'),
    ]
    
    EFFECTIVENESS_LEVELS = [
        ('low', 'Low (0-25%)'),
        ('medium', 'Medium (26-75%)'),
        ('high', 'High (76-100%)'),
    ]
    
    name = models.CharField(max_length=200)
    strategy_type = models.CharField(max_length=30, choices=STRATEGY_TYPES)
    description = models.TextField()
    implementation_guidelines = models.TextField()
    effectiveness_score = models.IntegerField(
        validators=[MinValueValidator(0), MaxValueValidator(100)],
        help_text="Expected effectiveness (0-100)"
    )
    cost_level = models.CharField(max_length=10, choices=[
        ('low', 'Low Cost'),
        ('medium', 'Medium Cost'),
        ('high', 'High Cost'),
    ])
    implementation_complexity = models.CharField(max_length=10, choices=[
        ('low', 'Low Complexity'),
        ('medium', 'Medium Complexity'),
        ('high', 'High Complexity'),
    ])
    applicable_risks = models.ManyToManyField(PrivacyRisk, related_name='mitigation_strategies')
    applicable_data_types = models.ManyToManyField(DataType, related_name='mitigation_strategies')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.name} ({self.get_strategy_type_display()})"


class MitigationImplementation(models.Model):
    """Represents implementation of mitigation strategies for specific vehicles"""
    IMPLEMENTATION_STATUS = [
        ('planned', 'Planned'),
        ('in_progress', 'In Progress'),
        ('implemented', 'Implemented'),
        ('testing', 'Testing'),
        ('active', 'Active'),
        ('maintenance', 'Maintenance'),
        ('deprecated', 'Deprecated'),
    ]
    
    vehicle = models.ForeignKey('risk_assessment.Vehicle', on_delete=models.CASCADE, related_name='mitigations')
    strategy = models.ForeignKey(MitigationStrategy, on_delete=models.CASCADE)
    status = models.CharField(max_length=20, choices=IMPLEMENTATION_STATUS, default='planned')
    implementation_date = models.DateTimeField(null=True, blank=True)
    effectiveness_achieved = models.IntegerField(
        validators=[MinValueValidator(0), MaxValueValidator(100)],
        null=True,
        blank=True,
        help_text="Actual effectiveness achieved (0-100)"
    )
    cost_incurred = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    implementation_notes = models.TextField(blank=True)
    implemented_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name='implemented_mitigations')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.vehicle.vehicle_id} - {self.strategy.name}"


class MitigationRecommendation(models.Model):
    """Represents AI-generated recommendations for mitigation strategies"""
    RECOMMENDATION_TYPES = [
        ('immediate', 'Immediate Action Required'),
        ('short_term', 'Short Term (1-3 months)'),
        ('medium_term', 'Medium Term (3-12 months)'),
        ('long_term', 'Long Term (1+ years)'),
    ]
    
    PRIORITY_LEVELS = [
        ('low', 'Low Priority'),
        ('medium', 'Medium Priority'),
        ('high', 'High Priority'),
        ('critical', 'Critical Priority'),
    ]
    
    vehicle = models.ForeignKey('risk_assessment.Vehicle', on_delete=models.CASCADE, related_name='recommendations')
    privacy_risk = models.ForeignKey(PrivacyRisk, on_delete=models.CASCADE)
    recommended_strategy = models.ForeignKey(MitigationStrategy, on_delete=models.CASCADE)
    recommendation_type = models.CharField(max_length=20, choices=RECOMMENDATION_TYPES)
    priority = models.CharField(max_length=10, choices=PRIORITY_LEVELS)
    expected_effectiveness = models.IntegerField(
        validators=[MinValueValidator(0), MaxValueValidator(100)],
        help_text="Expected effectiveness of this recommendation (0-100)"
    )
    estimated_cost = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    estimated_implementation_time = models.IntegerField(
        null=True, 
        blank=True, 
        help_text="Estimated implementation time in days"
    )
    rationale = models.TextField(help_text="Reasoning behind this recommendation")
    confidence_score = models.FloatField(
        validators=[MinValueValidator(0), MaxValueValidator(1)],
        help_text="AI confidence in this recommendation (0-1)"
    )
    is_approved = models.BooleanField(default=False)
    approved_by = models.ForeignKey(
        User, 
        on_delete=models.SET_NULL, 
        null=True, 
        blank=True, 
        related_name='approved_recommendations'
    )
    approved_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"Recommendation for {self.vehicle.vehicle_id} - {self.recommended_strategy.name}"


class MitigationEffectiveness(models.Model):
    """Tracks the effectiveness of implemented mitigation strategies"""
    implementation = models.ForeignKey(MitigationImplementation, on_delete=models.CASCADE, related_name='effectiveness_metrics')
    measurement_date = models.DateTimeField()
    effectiveness_score = models.IntegerField(
        validators=[MinValueValidator(0), MaxValueValidator(100)],
        help_text="Measured effectiveness (0-100)"
    )
    risk_reduction = models.FloatField(
        validators=[MinValueValidator(0), MaxValueValidator(100)],
        help_text="Percentage reduction in risk score"
    )
    metrics_data = models.JSONField(
        default=dict,
        help_text="Additional metrics and measurements"
    )
    notes = models.TextField(blank=True)
    measured_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name='effectiveness_measurements')
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"Effectiveness for {self.implementation.vehicle.vehicle_id} - {self.measurement_date}"


class ComplianceFramework(models.Model):
    """Represents different privacy compliance frameworks"""
    FRAMEWORK_TYPES = [
        ('gdpr', 'GDPR (General Data Protection Regulation)'),
        ('ccpa', 'CCPA (California Consumer Privacy Act)'),
        ('pipeda', 'PIPEDA (Personal Information Protection and Electronic Documents Act)'),
        ('iso27001', 'ISO 27001'),
        ('nist', 'NIST Privacy Framework'),
        ('custom', 'Custom Framework'),
    ]
    
    name = models.CharField(max_length=200)
    framework_type = models.CharField(max_length=20, choices=FRAMEWORK_TYPES)
    version = models.CharField(max_length=50)
    description = models.TextField()
    applicable_regions = models.JSONField(
        default=list,
        help_text="List of applicable regions/countries"
    )
    requirements = models.JSONField(
        default=dict,
        help_text="Framework requirements and controls"
    )
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.name} ({self.version})"


class ComplianceAssessment(models.Model):
    """Assesses compliance with privacy frameworks"""
    ASSESSMENT_STATUS = [
        ('pending', 'Pending'),
        ('in_progress', 'In Progress'),
        ('completed', 'Completed'),
        ('non_compliant', 'Non-Compliant'),
        ('compliant', 'Compliant'),
    ]
    
    vehicle = models.ForeignKey('risk_assessment.Vehicle', on_delete=models.CASCADE, related_name='compliance_assessments')
    framework = models.ForeignKey(ComplianceFramework, on_delete=models.CASCADE)
    status = models.CharField(max_length=20, choices=ASSESSMENT_STATUS, default='pending')
    compliance_score = models.FloatField(
        validators=[MinValueValidator(0), MaxValueValidator(100)],
        null=True,
        blank=True,
        help_text="Overall compliance score (0-100)"
    )
    assessment_date = models.DateTimeField(auto_now_add=True)
    assessor = models.ForeignKey(User, on_delete=models.CASCADE, related_name='compliance_assessments')
    findings = models.TextField(blank=True)
    recommendations = models.TextField(blank=True)
    next_assessment_date = models.DateTimeField(null=True, blank=True)
    
    def __str__(self):
        return f"{self.vehicle.vehicle_id} - {self.framework.name} - {self.assessment_date}"