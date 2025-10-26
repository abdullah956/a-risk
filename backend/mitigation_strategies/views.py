from rest_framework import viewsets, filters, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from django.db.models import Avg, Count, Q
from .models import (
    MitigationStrategy, MitigationImplementation, MitigationRecommendation,
    MitigationEffectiveness, ComplianceFramework, ComplianceAssessment
)
from .serializers import (
    MitigationStrategySerializer, MitigationImplementationSerializer,
    MitigationRecommendationSerializer, MitigationEffectivenessSerializer,
    ComplianceFrameworkSerializer, ComplianceAssessmentSerializer,
    MitigationRecommendationCreateSerializer, MitigationImplementationCreateSerializer
)


class MitigationStrategyViewSet(viewsets.ModelViewSet):
    queryset = MitigationStrategy.objects.all()
    serializer_class = MitigationStrategySerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['strategy_type', 'cost_level', 'implementation_complexity']
    search_fields = ['name', 'description']
    ordering_fields = ['name', 'effectiveness_score', 'created_at']
    ordering = ['name']
    
    @action(detail=False, methods=['get'])
    def recommendations(self, request):
        """Get AI-generated recommendations for mitigation strategies"""
        vehicle_id = request.query_params.get('vehicle_id')
        risk_id = request.query_params.get('risk_id')
        
        queryset = MitigationRecommendation.objects.all()
        
        if vehicle_id:
            queryset = queryset.filter(vehicle_id=vehicle_id)
        if risk_id:
            queryset = queryset.filter(privacy_risk_id=risk_id)
        
        # Order by confidence score and priority
        queryset = queryset.order_by('-confidence_score', '-priority')
        
        serializer = self.get_serializer(queryset, many=True)
        return Response(serializer.data)


class MitigationImplementationViewSet(viewsets.ModelViewSet):
    queryset = MitigationImplementation.objects.all()
    serializer_class = MitigationImplementationSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['vehicle', 'strategy', 'status']
    search_fields = ['vehicle__vehicle_id', 'strategy__name', 'implementation_notes']
    ordering_fields = ['implementation_date', 'effectiveness_achieved', 'created_at']
    ordering = ['-implementation_date']
    
    def get_serializer_class(self):
        if self.action in ['create', 'update', 'partial_update']:
            return MitigationImplementationCreateSerializer
        return MitigationImplementationSerializer
    
    @action(detail=True, methods=['post'])
    def measure_effectiveness(self, request, pk=None):
        """Measure effectiveness of a mitigation implementation"""
        implementation = self.get_object()
        
        effectiveness_data = request.data
        effectiveness_data['implementation'] = implementation.id
        effectiveness_data['measured_by'] = request.user.id
        
        serializer = MitigationEffectivenessSerializer(data=effectiveness_data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    @action(detail=False, methods=['get'])
    def effectiveness_summary(self, request):
        """Get effectiveness summary for all implementations"""
        vehicle_id = request.query_params.get('vehicle_id')
        
        queryset = self.get_queryset()
        if vehicle_id:
            queryset = queryset.filter(vehicle_id=vehicle_id)
        
        # Calculate average effectiveness
        avg_effectiveness = queryset.aggregate(
            avg_effectiveness=Avg('effectiveness_achieved')
        )['avg_effectiveness'] or 0
        
        # Count by status
        status_counts = queryset.values('status').annotate(count=Count('id'))
        
        # Get recent effectiveness measurements
        recent_measurements = MitigationEffectiveness.objects.filter(
            implementation__in=queryset
        ).order_by('-measurement_date')[:10]
        
        return Response({
            'average_effectiveness': round(avg_effectiveness, 2),
            'status_breakdown': list(status_counts),
            'recent_measurements': MitigationEffectivenessSerializer(recent_measurements, many=True).data
        })


class MitigationRecommendationViewSet(viewsets.ModelViewSet):
    queryset = MitigationRecommendation.objects.all()
    serializer_class = MitigationRecommendationSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['vehicle', 'privacy_risk', 'recommended_strategy', 'priority', 'is_approved']
    search_fields = ['vehicle__vehicle_id', 'privacy_risk__name', 'recommended_strategy__name']
    ordering_fields = ['confidence_score', 'priority', 'created_at']
    ordering = ['-confidence_score']
    
    def get_serializer_class(self):
        if self.action in ['create', 'update', 'partial_update']:
            return MitigationRecommendationCreateSerializer
        return MitigationRecommendationSerializer
    
    @action(detail=True, methods=['post'])
    def approve(self, request, pk=None):
        """Approve a mitigation recommendation"""
        recommendation = self.get_object()
        recommendation.is_approved = True
        recommendation.approved_by = request.user
        recommendation.save()
        return Response({'status': 'Recommendation approved'})
    
    @action(detail=True, methods=['post'])
    def reject(self, request, pk=None):
        """Reject a mitigation recommendation"""
        recommendation = self.get_object()
        recommendation.is_approved = False
        recommendation.save()
        return Response({'status': 'Recommendation rejected'})


class MitigationEffectivenessViewSet(viewsets.ModelViewSet):
    queryset = MitigationEffectiveness.objects.all()
    serializer_class = MitigationEffectivenessSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['implementation', 'measured_by']
    search_fields = ['implementation__vehicle__vehicle_id', 'implementation__strategy__name']
    ordering_fields = ['measurement_date', 'effectiveness_score', 'risk_reduction']
    ordering = ['-measurement_date']


class ComplianceFrameworkViewSet(viewsets.ModelViewSet):
    queryset = ComplianceFramework.objects.all()
    serializer_class = ComplianceFrameworkSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['framework_type', 'is_active']
    search_fields = ['name', 'description']
    ordering_fields = ['name', 'created_at']
    ordering = ['name']


class ComplianceAssessmentViewSet(viewsets.ModelViewSet):
    queryset = ComplianceAssessment.objects.all()
    serializer_class = ComplianceAssessmentSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['vehicle', 'framework', 'status', 'assessor']
    search_fields = ['vehicle__vehicle_id', 'framework__name', 'findings']
    ordering_fields = ['assessment_date', 'compliance_score']
    ordering = ['-assessment_date']
    
    @action(detail=False, methods=['get'])
    def compliance_summary(self, request):
        """Get compliance summary across all vehicles"""
        vehicle_id = request.query_params.get('vehicle_id')
        
        queryset = self.get_queryset()
        if vehicle_id:
            queryset = queryset.filter(vehicle_id=vehicle_id)
        
        # Calculate average compliance score
        avg_compliance = queryset.aggregate(
            avg_compliance=Avg('compliance_score')
        )['avg_compliance'] or 0
        
        # Count by status
        status_counts = queryset.values('status').annotate(count=Count('id'))
        
        # Count by framework
        framework_counts = queryset.values('framework__name').annotate(count=Count('id'))
        
        return Response({
            'average_compliance': round(avg_compliance, 2),
            'status_breakdown': list(status_counts),
            'framework_breakdown': list(framework_counts)
        })