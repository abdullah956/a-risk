from django.contrib import admin
from .models import (
    PrivacyControl, ControlImplementation, ConsentRecord, DataRetentionPolicy,
    DataProcessingActivity, PrivacyImpactAssessment, AuditLog
)


@admin.register(PrivacyControl)
class PrivacyControlAdmin(admin.ModelAdmin):
    list_display = ['name', 'control_type', 'category', 'effectiveness_rating', 'cost_rating']
    list_filter = ['control_type', 'category', 'effectiveness_rating', 'cost_rating']
    search_fields = ['name', 'description']
    filter_horizontal = ['applicable_data_types']
    ordering = ['name']


@admin.register(ControlImplementation)
class ControlImplementationAdmin(admin.ModelAdmin):
    list_display = ['vehicle', 'control', 'status', 'implementation_date', 'effectiveness_achieved']
    list_filter = ['status', 'control__control_type', 'implementation_date']
    search_fields = ['vehicle__vehicle_id', 'control__name']
    ordering = ['-implementation_date']


@admin.register(ConsentRecord)
class ConsentRecordAdmin(admin.ModelAdmin):
    list_display = ['vehicle', 'user_identifier', 'consent_type', 'status', 'granted_at']
    list_filter = ['consent_type', 'status', 'granted_at']
    search_fields = ['vehicle__vehicle_id', 'user_identifier']
    ordering = ['-granted_at']


@admin.register(DataRetentionPolicy)
class DataRetentionPolicyAdmin(admin.ModelAdmin):
    list_display = ['name', 'retention_type', 'retention_period_days', 'is_active']
    list_filter = ['retention_type', 'is_active']
    search_fields = ['name', 'description']
    filter_horizontal = ['data_types']
    ordering = ['name']


@admin.register(DataProcessingActivity)
class DataProcessingActivityAdmin(admin.ModelAdmin):
    list_display = ['activity_name', 'vehicle', 'purpose', 'legal_basis', 'is_active']
    list_filter = ['purpose', 'legal_basis', 'is_active', 'third_country_transfers']
    search_fields = ['activity_name', 'vehicle__vehicle_id', 'description']
    filter_horizontal = ['data_types']
    ordering = ['activity_name']


@admin.register(PrivacyImpactAssessment)
class PrivacyImpactAssessmentAdmin(admin.ModelAdmin):
    list_display = ['title', 'vehicle', 'status', 'risk_level', 'approval_required', 'created_at']
    list_filter = ['status', 'risk_level', 'approval_required', 'created_at']
    search_fields = ['title', 'vehicle__vehicle_id', 'description']
    ordering = ['-created_at']


@admin.register(AuditLog)
class AuditLogAdmin(admin.ModelAdmin):
    list_display = ['action_type', 'vehicle', 'user', 'timestamp', 'success']
    list_filter = ['action_type', 'success', 'timestamp']
    search_fields = ['vehicle__vehicle_id', 'description', 'user__username']
    ordering = ['-timestamp']
    readonly_fields = ['timestamp']