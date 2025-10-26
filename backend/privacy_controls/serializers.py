from rest_framework import serializers
from .models import (
    PrivacyControl, ControlImplementation, ConsentRecord, DataRetentionPolicy,
    DataProcessingActivity, PrivacyImpactAssessment, AuditLog
)


class PrivacyControlSerializer(serializers.ModelSerializer):
    applicable_data_types = serializers.StringRelatedField(many=True, read_only=True)
    
    class Meta:
        model = PrivacyControl
        fields = '__all__'
        read_only_fields = ['created_at', 'updated_at']


class ControlImplementationSerializer(serializers.ModelSerializer):
    vehicle = serializers.StringRelatedField(read_only=True)
    control = PrivacyControlSerializer(read_only=True)
    implemented_by = serializers.StringRelatedField(read_only=True)
    
    class Meta:
        model = ControlImplementation
        fields = '__all__'
        read_only_fields = ['created_at', 'updated_at']


class ConsentRecordSerializer(serializers.ModelSerializer):
    vehicle = serializers.StringRelatedField(read_only=True)
    data_types = serializers.StringRelatedField(many=True, read_only=True)
    
    class Meta:
        model = ConsentRecord
        fields = '__all__'
        read_only_fields = ['created_at']


class DataRetentionPolicySerializer(serializers.ModelSerializer):
    data_types = serializers.StringRelatedField(many=True, read_only=True)
    
    class Meta:
        model = DataRetentionPolicy
        fields = '__all__'
        read_only_fields = ['created_at', 'updated_at']


class DataProcessingActivitySerializer(serializers.ModelSerializer):
    vehicle = serializers.StringRelatedField(read_only=True)
    data_types = serializers.StringRelatedField(many=True, read_only=True)
    
    class Meta:
        model = DataProcessingActivity
        fields = '__all__'
        read_only_fields = ['created_at', 'updated_at']


class PrivacyImpactAssessmentSerializer(serializers.ModelSerializer):
    vehicle = serializers.StringRelatedField(read_only=True)
    processing_activity = DataProcessingActivitySerializer(read_only=True)
    approved_by = serializers.StringRelatedField(read_only=True)
    created_by = serializers.StringRelatedField(read_only=True)
    
    class Meta:
        model = PrivacyImpactAssessment
        fields = '__all__'
        read_only_fields = ['created_at', 'updated_at']


class AuditLogSerializer(serializers.ModelSerializer):
    vehicle = serializers.StringRelatedField(read_only=True)
    user = serializers.StringRelatedField(read_only=True)
    
    class Meta:
        model = AuditLog
        fields = '__all__'
        read_only_fields = ['timestamp']


class ConsentRecordCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = ConsentRecord
        fields = [
            'vehicle', 'user_identifier', 'data_types', 'consent_type',
            'purpose', 'expires_at', 'consent_method', 'ip_address', 'user_agent'
        ]


class ControlImplementationCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = ControlImplementation
        fields = [
            'vehicle', 'control', 'status', 'implementation_date',
            'configuration', 'effectiveness_achieved', 'cost_incurred', 'implementation_notes'
        ]
