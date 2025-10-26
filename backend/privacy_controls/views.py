from rest_framework import viewsets, filters, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from django.db.models import Avg, Count, Q
from .models import (
    PrivacyControl, ControlImplementation, ConsentRecord, DataRetentionPolicy,
    DataProcessingActivity, PrivacyImpactAssessment, AuditLog
)
from .serializers import (
    PrivacyControlSerializer, ControlImplementationSerializer,
    ConsentRecordSerializer, DataRetentionPolicySerializer,
    DataProcessingActivitySerializer, PrivacyImpactAssessmentSerializer,
    AuditLogSerializer, ConsentRecordCreateSerializer, ControlImplementationCreateSerializer
)


class PrivacyControlViewSet(viewsets.ModelViewSet):
    queryset = PrivacyControl.objects.all()
    serializer_class = PrivacyControlSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['control_type', 'category', 'effectiveness_rating', 'cost_rating']
    search_fields = ['name', 'description']
    ordering_fields = ['name', 'effectiveness_rating', 'created_at']
    ordering = ['name']


class ControlImplementationViewSet(viewsets.ModelViewSet):
    queryset = ControlImplementation.objects.all()
    serializer_class = ControlImplementationSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['vehicle', 'control', 'status']
    search_fields = ['vehicle__vehicle_id', 'control__name', 'implementation_notes']
    ordering_fields = ['implementation_date', 'effectiveness_achieved', 'created_at']
    ordering = ['-implementation_date']
    
    def get_serializer_class(self):
        if self.action in ['create', 'update', 'partial_update']:
            return ControlImplementationCreateSerializer
        return ControlImplementationSerializer


class ConsentRecordViewSet(viewsets.ModelViewSet):
    queryset = ConsentRecord.objects.all()
    serializer_class = ConsentRecordSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['vehicle', 'consent_type', 'status']
    search_fields = ['vehicle__vehicle_id', 'user_identifier', 'purpose']
    ordering_fields = ['granted_at', 'expires_at', 'created_at']
    ordering = ['-granted_at']
    
    def get_serializer_class(self):
        if self.action in ['create', 'update', 'partial_update']:
            return ConsentRecordCreateSerializer
        return ConsentRecordSerializer
    
    @action(detail=True, methods=['post'])
    def withdraw_consent(self, request, pk=None):
        """Withdraw user consent"""
        consent = self.get_object()
        consent.status = 'withdrawn'
        consent.withdrawn_at = timezone.now()
        consent.save()
        return Response({'status': 'Consent withdrawn'})
    
    @action(detail=False, methods=['get'])
    def consent_summary(self, request):
        """Get consent summary statistics"""
        vehicle_id = request.query_params.get('vehicle_id')
        
        queryset = self.get_queryset()
        if vehicle_id:
            queryset = queryset.filter(vehicle_id=vehicle_id)
        
        total_consents = queryset.count()
        active_consents = queryset.filter(status='active').count()
        withdrawn_consents = queryset.filter(status='withdrawn').count()
        expired_consents = queryset.filter(status='expired').count()
        
        consent_types = queryset.values('consent_type').annotate(
            count=Count('id')
        ).order_by('-count')
        
        return Response({
            'total_consents': total_consents,
            'active_consents': active_consents,
            'withdrawn_consents': withdrawn_consents,
            'expired_consents': expired_consents,
            'consent_types': list(consent_types)
        })


class DataRetentionPolicyViewSet(viewsets.ModelViewSet):
    queryset = DataRetentionPolicy.objects.all()
    serializer_class = DataRetentionPolicySerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['retention_type', 'is_active']
    search_fields = ['name', 'description']
    ordering_fields = ['name', 'retention_period_days', 'created_at']
    ordering = ['name']


class DataProcessingActivityViewSet(viewsets.ModelViewSet):
    queryset = DataProcessingActivity.objects.all()
    serializer_class = DataProcessingActivitySerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['vehicle', 'purpose', 'legal_basis', 'is_active', 'third_country_transfers']
    search_fields = ['activity_name', 'vehicle__vehicle_id', 'description']
    ordering_fields = ['activity_name', 'created_at']
    ordering = ['activity_name']


class PrivacyImpactAssessmentViewSet(viewsets.ModelViewSet):
    queryset = PrivacyImpactAssessment.objects.all()
    serializer_class = PrivacyImpactAssessmentSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['vehicle', 'status', 'risk_level', 'approval_required']
    search_fields = ['title', 'vehicle__vehicle_id', 'description']
    ordering_fields = ['created_at', 'risk_level']
    ordering = ['-created_at']
    
    @action(detail=True, methods=['post'])
    def approve(self, request, pk=None):
        """Approve a Privacy Impact Assessment"""
        pia = self.get_object()
        pia.status = 'approved'
        pia.approved_by = request.user
        pia.approved_at = timezone.now()
        pia.save()
        return Response({'status': 'PIA approved'})
    
    @action(detail=True, methods=['post'])
    def reject(self, request, pk=None):
        """Reject a Privacy Impact Assessment"""
        pia = self.get_object()
        pia.status = 'rejected'
        pia.save()
        return Response({'status': 'PIA rejected'})


class AuditLogViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = AuditLog.objects.all()
    serializer_class = AuditLogSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['vehicle', 'action_type', 'user', 'success']
    search_fields = ['vehicle__vehicle_id', 'description', 'user__username']
    ordering_fields = ['timestamp']
    ordering = ['-timestamp']
    
    @action(detail=False, methods=['get'])
    def activity_summary(self, request):
        """Get activity summary from audit logs"""
        vehicle_id = request.query_params.get('vehicle_id')
        days = int(request.query_params.get('days', 7))
        
        from django.utils import timezone
        from datetime import timedelta
        
        start_date = timezone.now() - timedelta(days=days)
        
        queryset = self.get_queryset().filter(timestamp__gte=start_date)
        if vehicle_id:
            queryset = queryset.filter(vehicle_id=vehicle_id)
        
        total_activities = queryset.count()
        successful_activities = queryset.filter(success=True).count()
        failed_activities = queryset.filter(success=False).count()
        
        action_types = queryset.values('action_type').annotate(
            count=Count('id')
        ).order_by('-count')
        
        daily_activity = queryset.extra(
            select={'day': 'date(timestamp)'}
        ).values('day').annotate(
            count=Count('id')
        ).order_by('day')
        
        return Response({
            'total_activities': total_activities,
            'successful_activities': successful_activities,
            'failed_activities': failed_activities,
            'action_types': list(action_types),
            'daily_activity': list(daily_activity)
        })