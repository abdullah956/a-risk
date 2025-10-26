from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator, MaxValueValidator


class Vehicle(models.Model):
    """Represents an autonomous vehicle in the fleet"""
    VEHICLE_TYPES = [
        ('passenger', 'Passenger Vehicle'),
        ('truck', 'Truck'),
        ('bus', 'Bus'),
        ('delivery', 'Delivery Vehicle'),
    ]
    
    vehicle_id = models.CharField(max_length=100, unique=True)
    make = models.CharField(max_length=100)
    model = models.CharField(max_length=100)
    year = models.IntegerField()
    vehicle_type = models.CharField(max_length=20, choices=VEHICLE_TYPES)
    license_plate = models.CharField(max_length=20, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_active = models.BooleanField(default=True)
    
    def __str__(self):
        return f"{self.make} {self.model} ({self.vehicle_id})"


class DataType(models.Model):
    """Represents different types of data collected by autonomous vehicles"""
    DATA_CATEGORIES = [
        ('location', 'Location Data'),
        ('sensor', 'Sensor Data'),
        ('camera', 'Camera/Visual Data'),
        ('audio', 'Audio Data'),
        ('behavioral', 'Behavioral Data'),
        ('biometric', 'Biometric Data'),
        ('communication', 'Communication Data'),
    ]
    
    name = models.CharField(max_length=100, unique=True)
    category = models.CharField(max_length=20, choices=DATA_CATEGORIES)
    description = models.TextField()
    sensitivity_level = models.IntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(5)],
        help_text="1=Low, 2=Medium-Low, 3=Medium, 4=High, 5=Critical"
    )
    retention_period_days = models.IntegerField(default=365)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.name} ({self.get_category_display()})"


class PrivacyRisk(models.Model):
    """Represents different types of privacy risks"""
    RISK_CATEGORIES = [
        ('data_breach', 'Data Breach'),
        ('unauthorized_access', 'Unauthorized Access'),
        ('data_misuse', 'Data Misuse'),
        ('surveillance', 'Surveillance'),
        ('profiling', 'Profiling'),
        ('location_tracking', 'Location Tracking'),
        ('biometric_abuse', 'Biometric Data Abuse'),
        ('third_party_sharing', 'Third Party Data Sharing'),
    ]
    
    RISK_LEVELS = [
        ('low', 'Low'),
        ('medium', 'Medium'),
        ('high', 'High'),
        ('critical', 'Critical'),
    ]
    
    name = models.CharField(max_length=200)
    category = models.CharField(max_length=30, choices=RISK_CATEGORIES)
    description = models.TextField()
    risk_level = models.CharField(max_length=10, choices=RISK_LEVELS)
    impact_score = models.IntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(10)],
        help_text="Impact severity (1-10)"
    )
    likelihood_score = models.IntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(10)],
        help_text="Likelihood of occurrence (1-10)"
    )
    affected_data_types = models.ManyToManyField(DataType, related_name='privacy_risks')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    @property
    def risk_score(self):
        """Calculate overall risk score"""
        return self.impact_score * self.likelihood_score
    
    def __str__(self):
        return f"{self.name} ({self.get_risk_level_display()})"


class RiskAssessment(models.Model):
    """Represents a risk assessment for a specific vehicle and time period"""
    ASSESSMENT_STATUS = [
        ('pending', 'Pending'),
        ('in_progress', 'In Progress'),
        ('completed', 'Completed'),
        ('reviewed', 'Reviewed'),
    ]
    
    vehicle = models.ForeignKey(Vehicle, on_delete=models.CASCADE, related_name='risk_assessments')
    assessor = models.ForeignKey(User, on_delete=models.CASCADE, related_name='assessments')
    assessment_date = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, choices=ASSESSMENT_STATUS, default='pending')
    overall_risk_score = models.FloatField(
        validators=[MinValueValidator(0), MaxValueValidator(100)],
        help_text="Overall risk score (0-100)"
    )
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"Assessment for {self.vehicle.vehicle_id} - {self.assessment_date.strftime('%Y-%m-%d')}"


class RiskAssessmentDetail(models.Model):
    """Detailed risk assessment for specific privacy risks"""
    assessment = models.ForeignKey(RiskAssessment, on_delete=models.CASCADE, related_name='details')
    privacy_risk = models.ForeignKey(PrivacyRisk, on_delete=models.CASCADE)
    current_risk_score = models.FloatField(
        validators=[MinValueValidator(0), MaxValueValidator(100)],
        help_text="Current risk score for this specific risk"
    )
    mitigation_effectiveness = models.FloatField(
        validators=[MinValueValidator(0), MaxValueValidator(100)],
        default=0,
        help_text="Effectiveness of current mitigations (0-100)"
    )
    residual_risk_score = models.FloatField(
        validators=[MinValueValidator(0), MaxValueValidator(100)],
        help_text="Residual risk after mitigations"
    )
    evidence = models.TextField(help_text="Evidence supporting the assessment")
    recommendations = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.assessment.vehicle.vehicle_id} - {self.privacy_risk.name}"


class DataCollectionEvent(models.Model):
    """Represents data collection events from vehicles"""
    EVENT_TYPES = [
        ('automatic', 'Automatic Collection'),
        ('manual', 'Manual Collection'),
        ('emergency', 'Emergency Collection'),
        ('maintenance', 'Maintenance Collection'),
    ]
    
    vehicle = models.ForeignKey(Vehicle, on_delete=models.CASCADE, related_name='data_events')
    data_type = models.ForeignKey(DataType, on_delete=models.CASCADE)
    event_type = models.CharField(max_length=20, choices=EVENT_TYPES)
    timestamp = models.DateTimeField()
    location_lat = models.FloatField(null=True, blank=True)
    location_lng = models.FloatField(null=True, blank=True)
    data_volume_mb = models.FloatField(default=0)
    collection_purpose = models.TextField()
    consent_obtained = models.BooleanField(default=False)
    retention_until = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.vehicle.vehicle_id} - {self.data_type.name} - {self.timestamp}"


class RiskAlert(models.Model):
    """Represents risk alerts and notifications"""
    ALERT_TYPES = [
        ('high_risk', 'High Risk Detected'),
        ('data_breach', 'Potential Data Breach'),
        ('unauthorized_access', 'Unauthorized Access Attempt'),
        ('policy_violation', 'Policy Violation'),
        ('system_anomaly', 'System Anomaly'),
    ]
    
    ALERT_STATUS = [
        ('active', 'Active'),
        ('acknowledged', 'Acknowledged'),
        ('resolved', 'Resolved'),
        ('false_positive', 'False Positive'),
    ]
    
    vehicle = models.ForeignKey(Vehicle, on_delete=models.CASCADE, related_name='alerts')
    alert_type = models.CharField(max_length=30, choices=ALERT_TYPES)
    title = models.CharField(max_length=200)
    description = models.TextField()
    risk_score = models.FloatField(
        validators=[MinValueValidator(0), MaxValueValidator(100)]
    )
    status = models.CharField(max_length=20, choices=ALERT_STATUS, default='active')
    created_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name='created_alerts')
    assigned_to = models.ForeignKey(
        User, 
        on_delete=models.SET_NULL, 
        null=True, 
        blank=True, 
        related_name='assigned_alerts'
    )
    created_at = models.DateTimeField(auto_now_add=True)
    resolved_at = models.DateTimeField(null=True, blank=True)
    
    def __str__(self):
        return f"{self.title} - {self.vehicle.vehicle_id}"