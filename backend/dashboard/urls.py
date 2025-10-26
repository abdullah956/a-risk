from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    DashboardConfigurationViewSet, DashboardWidgetViewSet,
    UserDashboardViewSet, UserDashboardWidgetViewSet,
    DashboardAlertViewSet, DashboardMetricViewSet,
    ReportTemplateViewSet, GeneratedReportViewSet,
    UserPreferenceViewSet
)

router = DefaultRouter()
router.register(r'configurations', DashboardConfigurationViewSet)
router.register(r'widgets', DashboardWidgetViewSet)
router.register(r'user-dashboards', UserDashboardViewSet)
router.register(r'user-dashboard-widgets', UserDashboardWidgetViewSet)
router.register(r'alerts', DashboardAlertViewSet)
router.register(r'metrics', DashboardMetricViewSet)
router.register(r'report-templates', ReportTemplateViewSet)
router.register(r'generated-reports', GeneratedReportViewSet)
router.register(r'preferences', UserPreferenceViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
