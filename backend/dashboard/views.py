from rest_framework import viewsets, filters, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from django.db.models import Avg, Count, Q
from .models import (
    DashboardConfiguration, DashboardWidget, UserDashboard, UserDashboardWidget,
    DashboardAlert, DashboardMetric, ReportTemplate, GeneratedReport, UserPreference
)
from .serializers import (
    DashboardConfigurationSerializer, DashboardWidgetSerializer,
    UserDashboardSerializer, UserDashboardWidgetSerializer,
    DashboardAlertSerializer, DashboardMetricSerializer,
    ReportTemplateSerializer, GeneratedReportSerializer,
    UserPreferenceSerializer, DashboardWidgetCreateSerializer, UserDashboardCreateSerializer
)


class DashboardConfigurationViewSet(viewsets.ModelViewSet):
    queryset = DashboardConfiguration.objects.all()
    serializer_class = DashboardConfigurationSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['user__username']
    ordering = ['user__username']


class DashboardWidgetViewSet(viewsets.ModelViewSet):
    queryset = DashboardWidget.objects.all()
    serializer_class = DashboardWidgetSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['widget_type', 'is_active']
    search_fields = ['name', 'title', 'description']
    ordering_fields = ['name', 'created_at']
    ordering = ['name']


class UserDashboardViewSet(viewsets.ModelViewSet):
    queryset = UserDashboard.objects.all()
    serializer_class = UserDashboardSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['user', 'is_default', 'is_public']
    search_fields = ['name', 'user__username']
    ordering_fields = ['name', 'created_at']
    ordering = ['-created_at']
    
    def get_serializer_class(self):
        if self.action in ['create', 'update', 'partial_update']:
            return UserDashboardCreateSerializer
        return UserDashboardSerializer
    
    @action(detail=True, methods=['post'])
    def add_widget(self, request, pk=None):
        """Add a widget to the dashboard"""
        dashboard = self.get_object()
        widget_data = request.data
        widget_data['user_dashboard'] = dashboard.id
        
        serializer = DashboardWidgetCreateSerializer(data=widget_data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    @action(detail=True, methods=['delete'])
    def remove_widget(self, request, pk=None):
        """Remove a widget from the dashboard"""
        dashboard = self.get_object()
        widget_id = request.data.get('widget_id')
        
        try:
            widget = UserDashboardWidget.objects.get(
                user_dashboard=dashboard,
                widget_id=widget_id
            )
            widget.delete()
            return Response({'status': 'Widget removed'})
        except UserDashboardWidget.DoesNotExist:
            return Response(
                {'error': 'Widget not found'}, 
                status=status.HTTP_404_NOT_FOUND
            )


class UserDashboardWidgetViewSet(viewsets.ModelViewSet):
    queryset = UserDashboardWidget.objects.all()
    serializer_class = UserDashboardWidgetSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['user_dashboard', 'widget', 'is_visible']
    search_fields = ['user_dashboard__name', 'widget__name']
    ordering_fields = ['position_x', 'position_y', 'created_at']
    ordering = ['user_dashboard', 'position_y', 'position_x']


class DashboardAlertViewSet(viewsets.ModelViewSet):
    queryset = DashboardAlert.objects.all()
    serializer_class = DashboardAlertSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['vehicle', 'alert_type', 'priority', 'is_read', 'is_resolved']
    search_fields = ['title', 'message', 'vehicle__vehicle_id']
    ordering_fields = ['created_at', 'priority']
    ordering = ['-created_at']
    
    @action(detail=True, methods=['post'])
    def mark_read(self, request, pk=None):
        """Mark an alert as read"""
        alert = self.get_object()
        alert.is_read = True
        alert.save()
        return Response({'status': 'Alert marked as read'})
    
    @action(detail=True, methods=['post'])
    def resolve(self, request, pk=None):
        """Resolve an alert"""
        alert = self.get_object()
        alert.is_resolved = True
        alert.resolved_by = request.user
        alert.resolved_at = timezone.now()
        alert.save()
        return Response({'status': 'Alert resolved'})
    
    @action(detail=False, methods=['get'])
    def summary(self, request):
        """Get alert summary statistics"""
        total_alerts = self.get_queryset().count()
        unread_alerts = self.get_queryset().filter(is_read=False).count()
        unresolved_alerts = self.get_queryset().filter(is_resolved=False).count()
        
        priority_breakdown = self.get_queryset().values('priority').annotate(
            count=Count('id')
        ).order_by('-count')
        
        alert_types = self.get_queryset().values('alert_type').annotate(
            count=Count('id')
        ).order_by('-count')
        
        return Response({
            'total_alerts': total_alerts,
            'unread_alerts': unread_alerts,
            'unresolved_alerts': unresolved_alerts,
            'priority_breakdown': list(priority_breakdown),
            'alert_types': list(alert_types)
        })


class DashboardMetricViewSet(viewsets.ModelViewSet):
    queryset = DashboardMetric.objects.all()
    serializer_class = DashboardMetricSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['vehicle', 'metric_type']
    search_fields = ['vehicle__vehicle_id']
    ordering_fields = ['timestamp', 'value']
    ordering = ['-timestamp']
    
    @action(detail=False, methods=['get'])
    def latest_metrics(self, request):
        """Get latest metrics for all vehicles"""
        vehicle_id = request.query_params.get('vehicle_id')
        
        queryset = self.get_queryset()
        if vehicle_id:
            queryset = queryset.filter(vehicle_id=vehicle_id)
        
        # Get latest metric for each type per vehicle
        latest_metrics = {}
        for metric_type, _ in DashboardMetric.METRIC_TYPES:
            latest = queryset.filter(metric_type=metric_type).order_by('-timestamp').first()
            if latest:
                latest_metrics[metric_type] = DashboardMetricSerializer(latest).data
        
        return Response(latest_metrics)
    
    @action(detail=False, methods=['get'])
    def metric_trends(self, request):
        """Get metric trends over time"""
        vehicle_id = request.query_params.get('vehicle_id')
        metric_type = request.query_params.get('metric_type')
        days = int(request.query_params.get('days', 30))
        
        from django.utils import timezone
        from datetime import timedelta
        
        start_date = timezone.now() - timedelta(days=days)
        
        queryset = self.get_queryset().filter(timestamp__gte=start_date)
        if vehicle_id:
            queryset = queryset.filter(vehicle_id=vehicle_id)
        if metric_type:
            queryset = queryset.filter(metric_type=metric_type)
        
        # Group by day and calculate averages
        daily_metrics = queryset.extra(
            select={'day': 'date(timestamp)'}
        ).values('day', 'metric_type').annotate(
            avg_value=Avg('value'),
            count=Count('id')
        ).order_by('day')
        
        return Response(list(daily_metrics))


class ReportTemplateViewSet(viewsets.ModelViewSet):
    queryset = ReportTemplate.objects.all()
    serializer_class = ReportTemplateSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['report_type', 'is_active', 'created_by']
    search_fields = ['name', 'description']
    ordering_fields = ['name', 'created_at']
    ordering = ['name']


class GeneratedReportViewSet(viewsets.ModelViewSet):
    queryset = GeneratedReport.objects.all()
    serializer_class = GeneratedReportSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['template', 'vehicle', 'status', 'generated_by']
    search_fields = ['title', 'vehicle__vehicle_id', 'generated_by__username']
    ordering_fields = ['generated_at']
    ordering = ['-generated_at']
    
    @action(detail=True, methods=['post'])
    def download(self, request, pk=None):
        """Record a download of the report"""
        report = self.get_object()
        report.download_count += 1
        report.save()
        return Response({'download_count': report.download_count})


class UserPreferenceViewSet(viewsets.ModelViewSet):
    queryset = UserPreference.objects.all()
    serializer_class = UserPreferenceSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['user__username']
    ordering = ['user__username']