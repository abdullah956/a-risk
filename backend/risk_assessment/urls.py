from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    VehicleViewSet, DataTypeViewSet, PrivacyRiskViewSet,
    RiskAssessmentViewSet, RiskAssessmentDetailViewSet,
    DataCollectionEventViewSet, RiskAlertViewSet
)

router = DefaultRouter()
router.register(r'vehicles', VehicleViewSet)
router.register(r'data-types', DataTypeViewSet)
router.register(r'privacy-risks', PrivacyRiskViewSet)
router.register(r'assessments', RiskAssessmentViewSet)
router.register(r'assessment-details', RiskAssessmentDetailViewSet)
router.register(r'data-events', DataCollectionEventViewSet)
router.register(r'alerts', RiskAlertViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
