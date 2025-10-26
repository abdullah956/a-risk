from rest_framework import viewsets, filters, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from django.db.models import Avg, Count, Q
from .models import (
    Vehicle, DataType, PrivacyRisk, RiskAssessment, 
    RiskAssessmentDetail, DataCollectionEvent, RiskAlert
)
from .serializers import (
    VehicleSerializer, DataTypeSerializer, PrivacyRiskSerializer,
    RiskAssessmentSerializer, RiskAssessmentDetailSerializer,
    DataCollectionEventSerializer, RiskAlertSerializer,
    RiskAssessmentCreateSerializer, RiskAssessmentDetailCreateSerializer
)


class VehicleViewSet(viewsets.ModelViewSet):
    queryset = Vehicle.objects.all()
    serializer_class = VehicleSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['vehicle_type', 'is_active', 'year', 'make']
    search_fields = ['vehicle_id', 'make', 'model', 'license_plate']
    ordering_fields = ['created_at', 'updated_at', 'year']
    ordering = ['vehicle_id']
    
    @action(detail=True, methods=['get'])
    def risk_summary(self, request, pk=None):
        """Get risk summary for a specific vehicle"""
        vehicle = self.get_object()
        latest_assessment = RiskAssessment.objects.filter(vehicle=vehicle).order_by('-assessment_date').first()
        
        if not latest_assessment:
            return Response({'message': 'No risk assessment found for this vehicle'})
        
        details = RiskAssessmentDetail.objects.filter(assessment=latest_assessment)
        
        risk_summary = {
            'vehicle': VehicleSerializer(vehicle).data,
            'overall_risk_score': latest_assessment.overall_risk_score,
            'assessment_date': latest_assessment.assessment_date,
            'risk_breakdown': [
                {
                    'risk_name': detail.privacy_risk.name,
                    'current_score': detail.current_risk_score,
                    'residual_score': detail.residual_risk_score,
                    'mitigation_effectiveness': detail.mitigation_effectiveness
                }
                for detail in details
            ],
            'total_risks': details.count(),
            'high_risk_count': details.filter(current_risk_score__gte=70).count(),
            'medium_risk_count': details.filter(current_risk_score__gte=40, current_risk_score__lt=70).count(),
            'low_risk_count': details.filter(current_risk_score__lt=40).count()
        }
        
        return Response(risk_summary)


class DataTypeViewSet(viewsets.ModelViewSet):
    queryset = DataType.objects.all()
    serializer_class = DataTypeSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['category', 'sensitivity_level']
    search_fields = ['name', 'description']
    ordering_fields = ['name', 'sensitivity_level', 'created_at']
    ordering = ['name']


class PrivacyRiskViewSet(viewsets.ModelViewSet):
    queryset = PrivacyRisk.objects.all()
    serializer_class = PrivacyRiskSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['category', 'risk_level', 'impact_score', 'likelihood_score']
    search_fields = ['name', 'description']
    ordering_fields = ['risk_score', 'impact_score', 'likelihood_score', 'created_at']
    ordering = ['-risk_score']


class RiskAssessmentViewSet(viewsets.ModelViewSet):
    queryset = RiskAssessment.objects.all()
    serializer_class = RiskAssessmentSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['vehicle', 'assessor', 'status']
    search_fields = ['vehicle__vehicle_id', 'notes']
    ordering_fields = ['assessment_date', 'overall_risk_score', 'created_at']
    ordering = ['-assessment_date']
    
    def get_serializer_class(self):
        if self.action in ['create', 'update', 'partial_update']:
            return RiskAssessmentCreateSerializer
        return RiskAssessmentSerializer
    
    @action(detail=True, methods=['post'])
    def add_detail(self, request, pk=None):
        """Add a risk assessment detail"""
        assessment = self.get_object()
        serializer = RiskAssessmentDetailCreateSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(assessment=assessment)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    @action(detail=False, methods=['get'])
    def risk_trends(self, request):
        """Get risk trends across all vehicles"""
        from django.utils import timezone
        from datetime import timedelta
        
        days = int(request.query_params.get('days', 30))
        start_date = timezone.now() - timedelta(days=days)
        
        assessments = RiskAssessment.objects.filter(
            assessment_date__gte=start_date
        ).order_by('assessment_date')
        
        trend_data = []
        for assessment in assessments:
            trend_data.append({
                'date': assessment.assessment_date,
                'vehicle_id': assessment.vehicle.vehicle_id,
                'risk_score': assessment.overall_risk_score,
                'vehicle_type': assessment.vehicle.vehicle_type
            })
        
        return Response(trend_data)


class RiskAssessmentDetailViewSet(viewsets.ModelViewSet):
    queryset = RiskAssessmentDetail.objects.all()
    serializer_class = RiskAssessmentDetailSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['assessment', 'privacy_risk']
    search_fields = ['privacy_risk__name', 'evidence', 'recommendations']
    ordering_fields = ['current_risk_score', 'residual_risk_score', 'created_at']
    ordering = ['-current_risk_score']


class DataCollectionEventViewSet(viewsets.ModelViewSet):
    queryset = DataCollectionEvent.objects.all()
    serializer_class = DataCollectionEventSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['vehicle', 'data_type', 'event_type', 'consent_obtained']
    search_fields = ['vehicle__vehicle_id', 'data_type__name', 'collection_purpose']
    ordering_fields = ['timestamp', 'data_volume_mb', 'created_at']
    ordering = ['-timestamp']


class RiskAlertViewSet(viewsets.ModelViewSet):
    queryset = RiskAlert.objects.all()
    serializer_class = RiskAlertSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['vehicle', 'alert_type', 'status', 'created_by', 'assigned_to']
    search_fields = ['title', 'description', 'vehicle__vehicle_id']
    ordering_fields = ['created_at', 'risk_score']
    ordering = ['-created_at']
    
    @action(detail=True, methods=['post'])
    def acknowledge(self, request, pk=None):
        """Acknowledge an alert"""
        alert = self.get_object()
        alert.status = 'acknowledged'
        alert.save()
        return Response({'status': 'Alert acknowledged'})
    
    @action(detail=True, methods=['post'])
    def resolve(self, request, pk=None):
        """Resolve an alert"""
        alert = self.get_object()
        alert.status = 'resolved'
        alert.resolved_at = timezone.now()
        alert.save()
        return Response({'status': 'Alert resolved'})
    
    @action(detail=False, methods=['get'])
    def summary(self, request):
        """Get alert summary statistics"""
        total_alerts = self.get_queryset().count()
        active_alerts = self.get_queryset().filter(status='active').count()
        resolved_alerts = self.get_queryset().filter(status='resolved').count()
        
        alert_types = self.get_queryset().values('alert_type').annotate(
            count=Count('id')
        ).order_by('-count')
        
        return Response({
            'total_alerts': total_alerts,
            'active_alerts': active_alerts,
            'resolved_alerts': resolved_alerts,
            'alert_types': list(alert_types)
        })