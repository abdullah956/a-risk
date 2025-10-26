from django.contrib import admin
from .models import (
    Vehicle, DataType, PrivacyRisk, RiskAssessment, 
    RiskAssessmentDetail, DataCollectionEvent, RiskAlert
)


@admin.register(Vehicle)
class VehicleAdmin(admin.ModelAdmin):
    list_display = ['vehicle_id', 'make', 'model', 'year', 'vehicle_type', 'is_active']
    list_filter = ['vehicle_type', 'is_active', 'year', 'make']
    search_fields = ['vehicle_id', 'make', 'model', 'license_plate']
    ordering = ['vehicle_id']


@admin.register(DataType)
class DataTypeAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'sensitivity_level', 'retention_period_days']
    list_filter = ['category', 'sensitivity_level']
    search_fields = ['name', 'description']
    ordering = ['name']


@admin.register(PrivacyRisk)
class PrivacyRiskAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'risk_level', 'impact_score', 'likelihood_score', 'risk_score']
    list_filter = ['category', 'risk_level', 'impact_score', 'likelihood_score']
    search_fields = ['name', 'description']
    filter_horizontal = ['affected_data_types']
    ordering = ['-impact_score', '-likelihood_score']


@admin.register(RiskAssessment)
class RiskAssessmentAdmin(admin.ModelAdmin):
    list_display = ['vehicle', 'assessor', 'assessment_date', 'status', 'overall_risk_score']
    list_filter = ['status', 'assessment_date', 'vehicle__vehicle_type']
    search_fields = ['vehicle__vehicle_id', 'assessor__username']
    ordering = ['-assessment_date']


@admin.register(RiskAssessmentDetail)
class RiskAssessmentDetailAdmin(admin.ModelAdmin):
    list_display = ['assessment', 'privacy_risk', 'current_risk_score', 'residual_risk_score', 'mitigation_effectiveness']
    list_filter = ['privacy_risk__category', 'privacy_risk__risk_level']
    search_fields = ['assessment__vehicle__vehicle_id', 'privacy_risk__name']
    ordering = ['-current_risk_score']


@admin.register(DataCollectionEvent)
class DataCollectionEventAdmin(admin.ModelAdmin):
    list_display = ['vehicle', 'data_type', 'event_type', 'timestamp', 'consent_obtained']
    list_filter = ['event_type', 'consent_obtained', 'timestamp', 'data_type__category']
    search_fields = ['vehicle__vehicle_id', 'data_type__name']
    ordering = ['-timestamp']


@admin.register(RiskAlert)
class RiskAlertAdmin(admin.ModelAdmin):
    list_display = ['title', 'vehicle', 'alert_type', 'status', 'risk_score', 'created_at']
    list_filter = ['alert_type', 'status', 'created_at']
    search_fields = ['title', 'vehicle__vehicle_id', 'description']
    ordering = ['-created_at']