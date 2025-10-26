from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    MitigationStrategyViewSet, MitigationImplementationViewSet,
    MitigationRecommendationViewSet, MitigationEffectivenessViewSet,
    ComplianceFrameworkViewSet, ComplianceAssessmentViewSet
)

router = DefaultRouter()
router.register(r'strategies', MitigationStrategyViewSet)
router.register(r'implementations', MitigationImplementationViewSet)
router.register(r'recommendations', MitigationRecommendationViewSet)
router.register(r'effectiveness', MitigationEffectivenessViewSet)
router.register(r'frameworks', ComplianceFrameworkViewSet)
router.register(r'assessments', ComplianceAssessmentViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
