from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator, MaxValueValidator
from risk_assessment.models import Vehicle


class DashboardConfiguration(models.Model):
    """Represents user-specific dashboard configurations"""
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='dashboard_config')
    layout_config = models.JSONField(
        default=dict,
        help_text="Dashboard layout and widget configuration"
    )
    default_time_range = models.CharField(
        max_length=20,
        default='7d',
        choices=[
            ('1d', '1 Day'),
            ('7d', '7 Days'),
            ('30d', '30 Days'),
            ('90d', '90 Days'),
            ('1y', '1 Year'),
        ]
    )
    refresh_interval = models.IntegerField(
        default=300,
        help_text="Auto-refresh interval in seconds"
    )
    notifications_enabled = models.BooleanField(default=True)
    email_alerts = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"Dashboard Config for {self.user.username}"


class DashboardWidget(models.Model):
    """Represents dashboard widgets and their configurations"""
    WIDGET_TYPES = [
        ('risk_score', 'Risk Score Gauge'),
        ('risk_trend', 'Risk Trend Chart'),
        ('alerts_summary', 'Alerts Summary'),
        ('mitigation_status', 'Mitigation Status'),
        ('compliance_status', 'Compliance Status'),
        ('data_flow', 'Data Flow Diagram'),
        ('privacy_controls', 'Privacy Controls Status'),
        ('consent_metrics', 'Consent Metrics'),
        ('retention_status', 'Data Retention Status'),
        ('audit_timeline', 'Audit Timeline'),
        ('vehicle_status', 'Vehicle Status'),
        ('custom_chart', 'Custom Chart'),
    ]
    
    name = models.CharField(max_length=200)
    widget_type = models.CharField(max_length=30, choices=WIDGET_TYPES)
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    configuration = models.JSONField(
        default=dict,
        help_text="Widget-specific configuration"
    )
    position_x = models.IntegerField(default=0)
    position_y = models.IntegerField(default=0)
    width = models.IntegerField(default=4)
    height = models.IntegerField(default=3)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.name} ({self.get_widget_type_display()})"


class UserDashboard(models.Model):
    """Represents user's personal dashboard layout"""
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='user_dashboards')
    name = models.CharField(max_length=200)
    widgets = models.ManyToManyField(DashboardWidget, through='UserDashboardWidget')
    is_default = models.BooleanField(default=False)
    is_public = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.name} - {self.user.username}"


class UserDashboardWidget(models.Model):
    """Through model for user dashboard widgets with position and configuration"""
    user_dashboard = models.ForeignKey(UserDashboard, on_delete=models.CASCADE)
    widget = models.ForeignKey(DashboardWidget, on_delete=models.CASCADE)
    position_x = models.IntegerField(default=0)
    position_y = models.IntegerField(default=0)
    width = models.IntegerField(default=4)
    height = models.IntegerField(default=3)
    custom_config = models.JSONField(
        default=dict,
        help_text="User-specific widget configuration"
    )
    is_visible = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        unique_together = ['user_dashboard', 'widget']
    
    def __str__(self):
        return f"{self.user_dashboard.name} - {self.widget.name}"


class DashboardAlert(models.Model):
    """Represents dashboard-specific alerts and notifications"""
    ALERT_TYPES = [
        ('risk_threshold', 'Risk Threshold Exceeded'),
        ('mitigation_failed', 'Mitigation Implementation Failed'),
        ('compliance_violation', 'Compliance Violation'),
        ('data_breach', 'Potential Data Breach'),
        ('system_error', 'System Error'),
        ('maintenance_required', 'Maintenance Required'),
    ]
    
    PRIORITY_LEVELS = [
        ('low', 'Low'),
        ('medium', 'Medium'),
        ('high', 'High'),
        ('critical', 'Critical'),
    ]
    
    title = models.CharField(max_length=200)
    alert_type = models.CharField(max_length=30, choices=ALERT_TYPES)
    priority = models.CharField(max_length=10, choices=PRIORITY_LEVELS)
    message = models.TextField()
    vehicle = models.ForeignKey(Vehicle, on_delete=models.CASCADE, related_name='dashboard_alerts')
    is_read = models.BooleanField(default=False)
    is_resolved = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    resolved_at = models.DateTimeField(null=True, blank=True)
    resolved_by = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='resolved_alerts'
    )
    
    def __str__(self):
        return f"{self.title} - {self.vehicle.vehicle_id}"


class DashboardMetric(models.Model):
    """Represents dashboard metrics and KPIs"""
    METRIC_TYPES = [
        ('risk_score', 'Overall Risk Score'),
        ('mitigation_effectiveness', 'Mitigation Effectiveness'),
        ('compliance_score', 'Compliance Score'),
        ('data_volume', 'Data Volume Processed'),
        ('consent_rate', 'Consent Rate'),
        ('breach_count', 'Security Breach Count'),
        ('control_coverage', 'Control Coverage'),
        ('audit_findings', 'Audit Findings Count'),
    ]
    
    vehicle = models.ForeignKey(Vehicle, on_delete=models.CASCADE, related_name='dashboard_metrics')
    metric_type = models.CharField(max_length=30, choices=METRIC_TYPES)
    value = models.FloatField()
    target_value = models.FloatField(null=True, blank=True)
    unit = models.CharField(max_length=50, blank=True)
    timestamp = models.DateTimeField()
    metadata = models.JSONField(
        default=dict,
        help_text="Additional metric metadata"
    )
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.get_metric_type_display()} - {self.vehicle.vehicle_id} - {self.timestamp}"


class ReportTemplate(models.Model):
    """Represents report templates for generating privacy reports"""
    REPORT_TYPES = [
        ('risk_assessment', 'Risk Assessment Report'),
        ('compliance_report', 'Compliance Report'),
        ('mitigation_status', 'Mitigation Status Report'),
        ('privacy_audit', 'Privacy Audit Report'),
        ('data_inventory', 'Data Inventory Report'),
        ('consent_report', 'Consent Management Report'),
        ('custom', 'Custom Report'),
    ]
    
    name = models.CharField(max_length=200)
    report_type = models.CharField(max_length=30, choices=REPORT_TYPES)
    description = models.TextField()
    template_config = models.JSONField(
        default=dict,
        help_text="Report template configuration"
    )
    is_active = models.BooleanField(default=True)
    created_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name='created_templates')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.name} ({self.get_report_type_display()})"


class GeneratedReport(models.Model):
    """Represents generated reports"""
    REPORT_STATUS = [
        ('generating', 'Generating'),
        ('completed', 'Completed'),
        ('failed', 'Failed'),
        ('expired', 'Expired'),
    ]
    
    template = models.ForeignKey(ReportTemplate, on_delete=models.CASCADE, related_name='generated_reports')
    vehicle = models.ForeignKey(Vehicle, on_delete=models.CASCADE, related_name='generated_reports')
    title = models.CharField(max_length=200)
    status = models.CharField(max_length=20, choices=REPORT_STATUS, default='generating')
    file_path = models.CharField(max_length=500, blank=True)
    parameters = models.JSONField(
        default=dict,
        help_text="Report generation parameters"
    )
    generated_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name='generated_reports')
    generated_at = models.DateTimeField(auto_now_add=True)
    expires_at = models.DateTimeField(null=True, blank=True)
    download_count = models.IntegerField(default=0)
    
    def __str__(self):
        return f"{self.title} - {self.vehicle.vehicle_id}"


class UserPreference(models.Model):
    """Represents user preferences for the dashboard"""
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='preferences')
    theme = models.CharField(
        max_length=20,
        default='light',
        choices=[
            ('light', 'Light Theme'),
            ('dark', 'Dark Theme'),
            ('auto', 'Auto (System)'),
        ]
    )
    language = models.CharField(max_length=10, default='en')
    timezone = models.CharField(max_length=50, default='UTC')
    date_format = models.CharField(max_length=20, default='YYYY-MM-DD')
    number_format = models.CharField(max_length=20, default='en-US')
    chart_colors = models.JSONField(
        default=list,
        help_text="Preferred chart color palette"
    )
    notification_settings = models.JSONField(
        default=dict,
        help_text="Notification preferences"
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"Preferences for {self.user.username}"