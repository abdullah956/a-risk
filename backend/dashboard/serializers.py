from rest_framework import serializers
from .models import (
    DashboardConfiguration, DashboardWidget, UserDashboard, UserDashboardWidget,
    DashboardAlert, DashboardMetric, ReportTemplate, GeneratedReport, UserPreference
)


class DashboardConfigurationSerializer(serializers.ModelSerializer):
    user = serializers.StringRelatedField(read_only=True)
    
    class Meta:
        model = DashboardConfiguration
        fields = '__all__'
        read_only_fields = ['created_at', 'updated_at']


class DashboardWidgetSerializer(serializers.ModelSerializer):
    class Meta:
        model = DashboardWidget
        fields = '__all__'
        read_only_fields = ['created_at', 'updated_at']


class UserDashboardWidgetSerializer(serializers.ModelSerializer):
    widget = DashboardWidgetSerializer(read_only=True)
    
    class Meta:
        model = UserDashboardWidget
        fields = '__all__'
        read_only_fields = ['created_at']


class UserDashboardSerializer(serializers.ModelSerializer):
    user = serializers.StringRelatedField(read_only=True)
    widgets = UserDashboardWidgetSerializer(many=True, read_only=True)
    
    class Meta:
        model = UserDashboard
        fields = '__all__'
        read_only_fields = ['created_at', 'updated_at']


class DashboardAlertSerializer(serializers.ModelSerializer):
    vehicle = serializers.StringRelatedField(read_only=True)
    resolved_by = serializers.StringRelatedField(read_only=True)
    
    class Meta:
        model = DashboardAlert
        fields = '__all__'
        read_only_fields = ['created_at']


class DashboardMetricSerializer(serializers.ModelSerializer):
    vehicle = serializers.StringRelatedField(read_only=True)
    
    class Meta:
        model = DashboardMetric
        fields = '__all__'
        read_only_fields = ['created_at']


class ReportTemplateSerializer(serializers.ModelSerializer):
    created_by = serializers.StringRelatedField(read_only=True)
    
    class Meta:
        model = ReportTemplate
        fields = '__all__'
        read_only_fields = ['created_at', 'updated_at']


class GeneratedReportSerializer(serializers.ModelSerializer):
    template = ReportTemplateSerializer(read_only=True)
    vehicle = serializers.StringRelatedField(read_only=True)
    generated_by = serializers.StringRelatedField(read_only=True)
    
    class Meta:
        model = GeneratedReport
        fields = '__all__'
        read_only_fields = ['generated_at']


class UserPreferenceSerializer(serializers.ModelSerializer):
    user = serializers.StringRelatedField(read_only=True)
    
    class Meta:
        model = UserPreference
        fields = '__all__'
        read_only_fields = ['created_at', 'updated_at']


class DashboardWidgetCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserDashboardWidget
        fields = [
            'widget', 'position_x', 'position_y', 'width', 'height',
            'custom_config', 'is_visible'
        ]


class UserDashboardCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserDashboard
        fields = ['name', 'is_default', 'is_public']
