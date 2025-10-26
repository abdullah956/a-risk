from rest_framework import serializers
from .models import (
    MitigationStrategy, MitigationImplementation, MitigationRecommendation,
    MitigationEffectiveness, ComplianceFramework, ComplianceAssessment
)


class MitigationStrategySerializer(serializers.ModelSerializer):
    applicable_risks = serializers.StringRelatedField(many=True, read_only=True)
    applicable_data_types = serializers.StringRelatedField(many=True, read_only=True)
    
    class Meta:
        model = MitigationStrategy
        fields = '__all__'
        read_only_fields = ['created_at', 'updated_at']


class MitigationImplementationSerializer(serializers.ModelSerializer):
    vehicle = serializers.StringRelatedField(read_only=True)
    strategy = MitigationStrategySerializer(read_only=True)
    implemented_by = serializers.StringRelatedField(read_only=True)
    
    class Meta:
        model = MitigationImplementation
        fields = '__all__'
        read_only_fields = ['created_at', 'updated_at']


class MitigationRecommendationSerializer(serializers.ModelSerializer):
    vehicle = serializers.StringRelatedField(read_only=True)
    privacy_risk = serializers.StringRelatedField(read_only=True)
    recommended_strategy = MitigationStrategySerializer(read_only=True)
    approved_by = serializers.StringRelatedField(read_only=True)
    
    class Meta:
        model = MitigationRecommendation
        fields = '__all__'
        read_only_fields = ['created_at']


class MitigationEffectivenessSerializer(serializers.ModelSerializer):
    implementation = MitigationImplementationSerializer(read_only=True)
    measured_by = serializers.StringRelatedField(read_only=True)
    
    class Meta:
        model = MitigationEffectiveness
        fields = '__all__'
        read_only_fields = ['created_at']


class ComplianceFrameworkSerializer(serializers.ModelSerializer):
    class Meta:
        model = ComplianceFramework
        fields = '__all__'
        read_only_fields = ['created_at', 'updated_at']


class ComplianceAssessmentSerializer(serializers.ModelSerializer):
    vehicle = serializers.StringRelatedField(read_only=True)
    framework = ComplianceFrameworkSerializer(read_only=True)
    assessor = serializers.StringRelatedField(read_only=True)
    
    class Meta:
        model = ComplianceAssessment
        fields = '__all__'
        read_only_fields = ['assessment_date']


class MitigationRecommendationCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = MitigationRecommendation
        fields = [
            'vehicle', 'privacy_risk', 'recommended_strategy', 'recommendation_type',
            'priority', 'expected_effectiveness', 'estimated_cost', 'estimated_implementation_time',
            'rationale', 'confidence_score'
        ]


class MitigationImplementationCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = MitigationImplementation
        fields = [
            'vehicle', 'strategy', 'status', 'implementation_date', 'effectiveness_achieved',
            'cost_incurred', 'implementation_notes'
        ]
