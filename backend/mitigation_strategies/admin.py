from django.contrib import admin
from .models import (
    MitigationStrategy, MitigationImplementation, MitigationRecommendation,
    MitigationEffectiveness, ComplianceFramework, ComplianceAssessment
)


@admin.register(MitigationStrategy)
class MitigationStrategyAdmin(admin.ModelAdmin):
    list_display = ['name', 'strategy_type', 'effectiveness_score', 'cost_level', 'implementation_complexity']
    list_filter = ['strategy_type', 'cost_level', 'implementation_complexity']
    search_fields = ['name', 'description']
    filter_horizontal = ['applicable_risks', 'applicable_data_types']
    ordering = ['name']


@admin.register(MitigationImplementation)
class MitigationImplementationAdmin(admin.ModelAdmin):
    list_display = ['vehicle', 'strategy', 'status', 'implementation_date', 'effectiveness_achieved']
    list_filter = ['status', 'strategy__strategy_type', 'implementation_date']
    search_fields = ['vehicle__vehicle_id', 'strategy__name']
    ordering = ['-implementation_date']


@admin.register(MitigationRecommendation)
class MitigationRecommendationAdmin(admin.ModelAdmin):
    list_display = ['vehicle', 'privacy_risk', 'recommended_strategy', 'priority', 'confidence_score', 'is_approved']
    list_filter = ['recommendation_type', 'priority', 'is_approved', 'created_at']
    search_fields = ['vehicle__vehicle_id', 'privacy_risk__name', 'recommended_strategy__name']
    ordering = ['-confidence_score']


@admin.register(MitigationEffectiveness)
class MitigationEffectivenessAdmin(admin.ModelAdmin):
    list_display = ['implementation', 'measurement_date', 'effectiveness_score', 'risk_reduction']
    list_filter = ['measurement_date', 'effectiveness_score']
    search_fields = ['implementation__vehicle__vehicle_id', 'implementation__strategy__name']
    ordering = ['-measurement_date']


@admin.register(ComplianceFramework)
class ComplianceFrameworkAdmin(admin.ModelAdmin):
    list_display = ['name', 'framework_type', 'version', 'is_active']
    list_filter = ['framework_type', 'is_active']
    search_fields = ['name', 'description']
    ordering = ['name']


@admin.register(ComplianceAssessment)
class ComplianceAssessmentAdmin(admin.ModelAdmin):
    list_display = ['vehicle', 'framework', 'status', 'compliance_score', 'assessment_date']
    list_filter = ['status', 'framework__framework_type', 'assessment_date']
    search_fields = ['vehicle__vehicle_id', 'framework__name']
    ordering = ['-assessment_date']