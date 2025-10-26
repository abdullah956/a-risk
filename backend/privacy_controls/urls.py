from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    PrivacyControlViewSet, ControlImplementationViewSet,
    ConsentRecordViewSet, DataRetentionPolicyViewSet,
    DataProcessingActivityViewSet, PrivacyImpactAssessmentViewSet,
    AuditLogViewSet
)

router = DefaultRouter()
router.register(r'controls', PrivacyControlViewSet)
router.register(r'control-implementations', ControlImplementationViewSet)
router.register(r'consent-records', ConsentRecordViewSet)
router.register(r'retention-policies', DataRetentionPolicyViewSet)
router.register(r'processing-activities', DataProcessingActivityViewSet)
router.register(r'privacy-impact-assessments', PrivacyImpactAssessmentViewSet)
router.register(r'audit-logs', AuditLogViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
