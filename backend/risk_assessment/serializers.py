from rest_framework import serializers
from .models import (
    Vehicle, DataType, PrivacyRisk, RiskAssessment, 
    RiskAssessmentDetail, DataCollectionEvent, RiskAlert
)


class VehicleSerializer(serializers.ModelSerializer):
    class Meta:
        model = Vehicle
        fields = '__all__'
        read_only_fields = ['created_at', 'updated_at']


class DataTypeSerializer(serializers.ModelSerializer):
    class Meta:
        model = DataType
        fields = '__all__'
        read_only_fields = ['created_at']


class PrivacyRiskSerializer(serializers.ModelSerializer):
    risk_score = serializers.ReadOnlyField()
    affected_data_types = DataTypeSerializer(many=True, read_only=True)
    
    class Meta:
        model = PrivacyRisk
        fields = '__all__'
        read_only_fields = ['created_at', 'updated_at']


class RiskAssessmentDetailSerializer(serializers.ModelSerializer):
    privacy_risk = PrivacyRiskSerializer(read_only=True)
    
    class Meta:
        model = RiskAssessmentDetail
        fields = '__all__'
        read_only_fields = ['created_at']


class RiskAssessmentSerializer(serializers.ModelSerializer):
    vehicle = VehicleSerializer(read_only=True)
    assessor = serializers.StringRelatedField(read_only=True)
    details = RiskAssessmentDetailSerializer(many=True, read_only=True)
    
    class Meta:
        model = RiskAssessment
        fields = '__all__'
        read_only_fields = ['created_at', 'updated_at']


class DataCollectionEventSerializer(serializers.ModelSerializer):
    vehicle = VehicleSerializer(read_only=True)
    data_type = DataTypeSerializer(read_only=True)
    
    class Meta:
        model = DataCollectionEvent
        fields = '__all__'
        read_only_fields = ['created_at']


class RiskAlertSerializer(serializers.ModelSerializer):
    vehicle = VehicleSerializer(read_only=True)
    created_by = serializers.StringRelatedField(read_only=True)
    assigned_to = serializers.StringRelatedField(read_only=True)
    
    class Meta:
        model = RiskAlert
        fields = '__all__'
        read_only_fields = ['created_at']


class RiskAssessmentCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = RiskAssessment
        fields = ['vehicle', 'overall_risk_score', 'notes']


class RiskAssessmentDetailCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = RiskAssessmentDetail
        fields = [
            'privacy_risk', 'current_risk_score', 'mitigation_effectiveness',
            'residual_risk_score', 'evidence', 'recommendations'
        ]
