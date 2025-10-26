from django.contrib import admin
from .models import (
    DashboardConfiguration, DashboardWidget, UserDashboard, UserDashboardWidget,
    DashboardAlert, DashboardMetric, ReportTemplate, GeneratedReport, UserPreference
)


@admin.register(DashboardConfiguration)
class DashboardConfigurationAdmin(admin.ModelAdmin):
    list_display = ['user', 'default_time_range', 'refresh_interval', 'notifications_enabled']
    list_filter = ['default_time_range', 'notifications_enabled', 'email_alerts']
    search_fields = ['user__username']
    ordering = ['user__username']


@admin.register(DashboardWidget)
class DashboardWidgetAdmin(admin.ModelAdmin):
    list_display = ['name', 'widget_type', 'title', 'is_active', 'created_at']
    list_filter = ['widget_type', 'is_active', 'created_at']
    search_fields = ['name', 'title', 'description']
    ordering = ['name']


@admin.register(UserDashboard)
class UserDashboardAdmin(admin.ModelAdmin):
    list_display = ['name', 'user', 'is_default', 'is_public', 'created_at']
    list_filter = ['is_default', 'is_public', 'created_at']
    search_fields = ['name', 'user__username']
    ordering = ['-created_at']


@admin.register(UserDashboardWidget)
class UserDashboardWidgetAdmin(admin.ModelAdmin):
    list_display = ['user_dashboard', 'widget', 'position_x', 'position_y', 'is_visible']
    list_filter = ['is_visible', 'widget__widget_type']
    search_fields = ['user_dashboard__name', 'widget__name']
    ordering = ['user_dashboard', 'position_y', 'position_x']


@admin.register(DashboardAlert)
class DashboardAlertAdmin(admin.ModelAdmin):
    list_display = ['title', 'alert_type', 'priority', 'vehicle', 'is_read', 'is_resolved', 'created_at']
    list_filter = ['alert_type', 'priority', 'is_read', 'is_resolved', 'created_at']
    search_fields = ['title', 'message', 'vehicle__vehicle_id']
    ordering = ['-created_at']


@admin.register(DashboardMetric)
class DashboardMetricAdmin(admin.ModelAdmin):
    list_display = ['vehicle', 'metric_type', 'value', 'target_value', 'timestamp']
    list_filter = ['metric_type', 'timestamp']
    search_fields = ['vehicle__vehicle_id']
    ordering = ['-timestamp']


@admin.register(ReportTemplate)
class ReportTemplateAdmin(admin.ModelAdmin):
    list_display = ['name', 'report_type', 'is_active', 'created_by', 'created_at']
    list_filter = ['report_type', 'is_active', 'created_at']
    search_fields = ['name', 'description']
    ordering = ['name']


@admin.register(GeneratedReport)
class GeneratedReportAdmin(admin.ModelAdmin):
    list_display = ['title', 'template', 'vehicle', 'status', 'generated_by', 'generated_at']
    list_filter = ['status', 'template__report_type', 'generated_at']
    search_fields = ['title', 'vehicle__vehicle_id', 'generated_by__username']
    ordering = ['-generated_at']


@admin.register(UserPreference)
class UserPreferenceAdmin(admin.ModelAdmin):
    list_display = ['user', 'theme', 'language', 'timezone', 'updated_at']
    list_filter = ['theme', 'language', 'timezone']
    search_fields = ['user__username']
    ordering = ['user__username']