from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator, MaxValueValidator
from risk_assessment.models import Vehicle, DataType


class PrivacyControl(models.Model):
    """Represents different types of privacy controls"""
    CONTROL_TYPES = [
        ('technical', 'Technical Control'),
        ('administrative', 'Administrative Control'),
        ('physical', 'Physical Control'),
        ('legal', 'Legal Control'),
    ]
    
    CONTROL_CATEGORIES = [
        ('access_control', 'Access Control'),
        ('data_encryption', 'Data Encryption'),
        ('anonymization', 'Data Anonymization'),
        ('consent_management', 'Consent Management'),
        ('data_retention', 'Data Retention'),
        ('audit_logging', 'Audit Logging'),
        ('data_minimization', 'Data Minimization'),
        ('purpose_limitation', 'Purpose Limitation'),
        ('transparency', 'Transparency'),
        ('user_rights', 'User Rights'),
    ]
    
    name = models.CharField(max_length=200)
    control_type = models.CharField(max_length=20, choices=CONTROL_TYPES)
    category = models.CharField(max_length=30, choices=CONTROL_CATEGORIES)
    description = models.TextField()
    implementation_guidelines = models.TextField()
    effectiveness_rating = models.IntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(5)],
        help_text="Effectiveness rating (1-5)"
    )
    cost_rating = models.IntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(5)],
        help_text="Cost rating (1-5, 1=low cost, 5=high cost)"
    )
    complexity_rating = models.IntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(5)],
        help_text="Implementation complexity (1-5, 1=simple, 5=complex)"
    )
    applicable_data_types = models.ManyToManyField(DataType, related_name='privacy_controls')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.name} ({self.get_control_type_display()})"


class ControlImplementation(models.Model):
    """Represents implementation of privacy controls for specific vehicles"""
    IMPLEMENTATION_STATUS = [
        ('planned', 'Planned'),
        ('in_progress', 'In Progress'),
        ('implemented', 'Implemented'),
        ('active', 'Active'),
        ('maintenance', 'Maintenance'),
        ('deprecated', 'Deprecated'),
        ('failed', 'Failed'),
    ]
    
    vehicle = models.ForeignKey(Vehicle, on_delete=models.CASCADE, related_name='control_implementations')
    control = models.ForeignKey(PrivacyControl, on_delete=models.CASCADE)
    status = models.CharField(max_length=20, choices=IMPLEMENTATION_STATUS, default='planned')
    implementation_date = models.DateTimeField(null=True, blank=True)
    configuration = models.JSONField(
        default=dict,
        help_text="Control-specific configuration parameters"
    )
    effectiveness_achieved = models.IntegerField(
        validators=[MinValueValidator(0), MaxValueValidator(100)],
        null=True,
        blank=True,
        help_text="Actual effectiveness achieved (0-100)"
    )
    cost_incurred = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    implementation_notes = models.TextField(blank=True)
    implemented_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name='implemented_controls')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.vehicle.vehicle_id} - {self.control.name}"


class ConsentRecord(models.Model):
    """Represents user consent for data processing"""
    CONSENT_TYPES = [
        ('explicit', 'Explicit Consent'),
        ('implied', 'Implied Consent'),
        ('opt_in', 'Opt-in Consent'),
        ('opt_out', 'Opt-out Consent'),
    ]
    
    CONSENT_STATUS = [
        ('active', 'Active'),
        ('withdrawn', 'Withdrawn'),
        ('expired', 'Expired'),
        ('pending', 'Pending'),
    ]
    
    vehicle = models.ForeignKey(Vehicle, on_delete=models.CASCADE, related_name='consent_records')
    user_identifier = models.CharField(max_length=200, help_text="Anonymous user identifier")
    data_types = models.ManyToManyField(DataType, related_name='consent_records')
    consent_type = models.CharField(max_length=20, choices=CONSENT_TYPES)
    status = models.CharField(max_length=20, choices=CONSENT_STATUS, default='active')
    purpose = models.TextField(help_text="Purpose for data processing")
    granted_at = models.DateTimeField()
    expires_at = models.DateTimeField(null=True, blank=True)
    withdrawn_at = models.DateTimeField(null=True, blank=True)
    consent_method = models.CharField(max_length=100, help_text="How consent was obtained")
    ip_address = models.GenericIPAddressField(null=True, blank=True)
    user_agent = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"Consent for {self.vehicle.vehicle_id} - {self.user_identifier}"


class DataRetentionPolicy(models.Model):
    """Represents data retention policies for different data types"""
    RETENTION_TYPES = [
        ('fixed_period', 'Fixed Period'),
        ('purpose_based', 'Purpose-based'),
        ('legal_requirement', 'Legal Requirement'),
        ('indefinite', 'Indefinite'),
    ]
    
    name = models.CharField(max_length=200)
    data_types = models.ManyToManyField(DataType, related_name='retention_policies')
    retention_type = models.CharField(max_length=20, choices=RETENTION_TYPES)
    retention_period_days = models.IntegerField(null=True, blank=True)
    legal_basis = models.TextField(help_text="Legal basis for retention")
    deletion_method = models.CharField(max_length=100, help_text="Method for data deletion")
    review_frequency_days = models.IntegerField(default=365)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.name} ({self.get_retention_type_display()})"


class DataProcessingActivity(models.Model):
    """Represents data processing activities and their legal basis"""
    LEGAL_BASIS = [
        ('consent', 'Consent'),
        ('contract', 'Contract'),
        ('legal_obligation', 'Legal Obligation'),
        ('vital_interests', 'Vital Interests'),
        ('public_task', 'Public Task'),
        ('legitimate_interests', 'Legitimate Interests'),
    ]
    
    PURPOSES = [
        ('navigation', 'Navigation and Routing'),
        ('safety', 'Safety and Security'),
        ('maintenance', 'Vehicle Maintenance'),
        ('analytics', 'Analytics and Research'),
        ('compliance', 'Regulatory Compliance'),
        ('marketing', 'Marketing and Personalization'),
    ]
    
    vehicle = models.ForeignKey(Vehicle, on_delete=models.CASCADE, related_name='processing_activities')
    activity_name = models.CharField(max_length=200)
    data_types = models.ManyToManyField(DataType, related_name='processing_activities')
    purpose = models.CharField(max_length=30, choices=PURPOSES)
    legal_basis = models.CharField(max_length=30, choices=LEGAL_BASIS)
    description = models.TextField()
    data_subjects = models.TextField(help_text="Description of data subjects")
    data_recipients = models.TextField(help_text="Who receives the data")
    third_country_transfers = models.BooleanField(default=False)
    third_countries = models.JSONField(
        default=list,
        help_text="List of third countries for data transfer"
    )
    safeguards = models.TextField(blank=True, help_text="Safeguards for data protection")
    retention_period = models.IntegerField(help_text="Retention period in days")
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.activity_name} - {self.vehicle.vehicle_id}"


class PrivacyImpactAssessment(models.Model):
    """Represents Privacy Impact Assessments (PIA)"""
    PIA_STATUS = [
        ('draft', 'Draft'),
        ('under_review', 'Under Review'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
        ('expired', 'Expired'),
    ]
    
    RISK_LEVELS = [
        ('low', 'Low Risk'),
        ('medium', 'Medium Risk'),
        ('high', 'High Risk'),
        ('very_high', 'Very High Risk'),
    ]
    
    vehicle = models.ForeignKey(Vehicle, on_delete=models.CASCADE, related_name='privacy_impact_assessments')
    processing_activity = models.ForeignKey(DataProcessingActivity, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    status = models.CharField(max_length=20, choices=PIA_STATUS, default='draft')
    risk_level = models.CharField(max_length=20, choices=RISK_LEVELS)
    description = models.TextField()
    data_flows = models.JSONField(
        default=dict,
        help_text="Data flow diagrams and descriptions"
    )
    identified_risks = models.TextField()
    mitigation_measures = models.TextField()
    residual_risks = models.TextField()
    approval_required = models.BooleanField(default=False)
    approved_by = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='approved_pias'
    )
    approved_at = models.DateTimeField(null=True, blank=True)
    created_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name='created_pias')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.title} - {self.vehicle.vehicle_id}"


class AuditLog(models.Model):
    """Represents audit logs for privacy-related activities"""
    ACTION_TYPES = [
        ('data_access', 'Data Access'),
        ('data_modification', 'Data Modification'),
        ('data_deletion', 'Data Deletion'),
        ('consent_granted', 'Consent Granted'),
        ('consent_withdrawn', 'Consent Withdrawn'),
        ('control_implemented', 'Control Implemented'),
        ('control_modified', 'Control Modified'),
        ('risk_assessed', 'Risk Assessed'),
        ('breach_detected', 'Breach Detected'),
        ('policy_updated', 'Policy Updated'),
    ]
    
    vehicle = models.ForeignKey(Vehicle, on_delete=models.CASCADE, related_name='audit_logs')
    action_type = models.CharField(max_length=30, choices=ACTION_TYPES)
    description = models.TextField()
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    ip_address = models.GenericIPAddressField(null=True, blank=True)
    user_agent = models.TextField(blank=True)
    affected_data = models.JSONField(
        default=dict,
        help_text="Information about affected data"
    )
    timestamp = models.DateTimeField(auto_now_add=True)
    success = models.BooleanField(default=True)
    error_message = models.TextField(blank=True)
    
    def __str__(self):
        return f"{self.action_type} - {self.vehicle.vehicle_id} - {self.timestamp}"