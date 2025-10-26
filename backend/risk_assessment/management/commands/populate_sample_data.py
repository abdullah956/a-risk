from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from risk_assessment.models import (
    Vehicle, DataType, PrivacyRisk, RiskAssessment, RiskAssessmentDetail,
    DataCollectionEvent, RiskAlert
)
from mitigation_strategies.models import (
    MitigationStrategy, MitigationImplementation, MitigationRecommendation,
    ComplianceFramework, ComplianceAssessment
)
from privacy_controls.models import (
    PrivacyControl, ControlImplementation, ConsentRecord, DataRetentionPolicy,
    DataProcessingActivity, PrivacyImpactAssessment
)
from dashboard.models import (
    DashboardWidget, UserDashboard, UserPreference, DashboardConfiguration
)
from django.utils import timezone
from datetime import timedelta
import random


class Command(BaseCommand):
    help = 'Populate the database with sample data for the Privacy Risk Mitigation Dashboard'

    def handle(self, *args, **options):
        self.stdout.write('Creating sample data...')
        
        # Create sample vehicles
        vehicles = self.create_vehicles()
        
        # Create data types
        data_types = self.create_data_types()
        
        # Create privacy risks
        privacy_risks = self.create_privacy_risks(data_types)
        
        # Create mitigation strategies
        mitigation_strategies = self.create_mitigation_strategies(privacy_risks, data_types)
        
        # Create privacy controls
        privacy_controls = self.create_privacy_controls(data_types)
        
        # Create compliance frameworks
        compliance_frameworks = self.create_compliance_frameworks()
        
        # Create sample risk assessments
        self.create_risk_assessments(vehicles, privacy_risks)
        
        # Create sample data collection events
        self.create_data_collection_events(vehicles, data_types)
        
        # Create sample risk alerts
        self.create_risk_alerts(vehicles)
        
        # Create sample mitigation implementations
        self.create_mitigation_implementations(vehicles, mitigation_strategies)
        
        # Create sample privacy control implementations
        self.create_control_implementations(vehicles, privacy_controls)
        
        # Create sample consent records
        self.create_consent_records(vehicles, data_types)
        
        # Create sample dashboard widgets
        self.create_dashboard_widgets()
        
        # Create user preferences
        self.create_user_preferences()
        
        self.stdout.write(
            self.style.SUCCESS('Successfully created sample data!')
        )

    def create_vehicles(self):
        vehicles_data = [
            {'vehicle_id': 'AV001', 'make': 'Tesla', 'model': 'Model S', 'year': 2023, 'vehicle_type': 'passenger', 'license_plate': 'AV001-TS'},
            {'vehicle_id': 'AV002', 'make': 'Waymo', 'model': 'Chrysler Pacifica', 'year': 2023, 'vehicle_type': 'passenger', 'license_plate': 'AV002-WM'},
            {'vehicle_id': 'AV003', 'make': 'Cruise', 'model': 'Chevrolet Bolt', 'year': 2023, 'vehicle_type': 'passenger', 'license_plate': 'AV003-CR'},
            {'vehicle_id': 'AV004', 'make': 'Aurora', 'model': 'Toyota Sienna', 'year': 2023, 'vehicle_type': 'passenger', 'license_plate': 'AV004-AR'},
            {'vehicle_id': 'AV005', 'make': 'TuSimple', 'model': 'Peterbilt 579', 'year': 2023, 'vehicle_type': 'truck', 'license_plate': 'AV005-TS'},
        ]
        
        vehicles = []
        for data in vehicles_data:
            vehicle, created = Vehicle.objects.get_or_create(
                vehicle_id=data['vehicle_id'],
                defaults=data
            )
            vehicles.append(vehicle)
        
        return vehicles

    def create_data_types(self):
        data_types_data = [
            {'name': 'GPS Location', 'category': 'location', 'description': 'Real-time GPS coordinates', 'sensitivity_level': 4, 'retention_period_days': 30},
            {'name': 'Camera Feed', 'category': 'camera', 'description': 'Video and image data from cameras', 'sensitivity_level': 5, 'retention_period_days': 7},
            {'name': 'Lidar Data', 'category': 'sensor', 'description': '3D point cloud data from lidar sensors', 'sensitivity_level': 3, 'retention_period_days': 14},
            {'name': 'Radar Data', 'category': 'sensor', 'description': 'Object detection data from radar', 'sensitivity_level': 2, 'retention_period_days': 30},
            {'name': 'Audio Recordings', 'category': 'audio', 'description': 'Voice commands and ambient audio', 'sensitivity_level': 5, 'retention_period_days': 1},
            {'name': 'Driving Behavior', 'category': 'behavioral', 'description': 'Acceleration, braking, and steering patterns', 'sensitivity_level': 3, 'retention_period_days': 90},
            {'name': 'Passenger Count', 'category': 'behavioral', 'description': 'Number of passengers in vehicle', 'sensitivity_level': 2, 'retention_period_days': 30},
        ]
        
        data_types = []
        for data in data_types_data:
            data_type, created = DataType.objects.get_or_create(
                name=data['name'],
                defaults=data
            )
            data_types.append(data_type)
        
        return data_types

    def create_privacy_risks(self, data_types):
        risks_data = [
            {
                'name': 'Location Tracking and Profiling',
                'category': 'location_tracking',
                'description': 'Continuous GPS tracking can reveal detailed patterns of movement and behavior',
                'risk_level': 'high',
                'impact_score': 8,
                'likelihood_score': 7,
                'affected_data_types': ['GPS Location', 'Driving Behavior']
            },
            {
                'name': 'Facial Recognition and Biometric Data',
                'category': 'biometric_abuse',
                'description': 'Camera data could be used for facial recognition without consent',
                'risk_level': 'critical',
                'impact_score': 9,
                'likelihood_score': 6,
                'affected_data_types': ['Camera Feed', 'Audio Recordings']
            },
            {
                'name': 'Data Breach and Unauthorized Access',
                'category': 'data_breach',
                'description': 'Sensitive data could be accessed by unauthorized parties',
                'risk_level': 'high',
                'impact_score': 8,
                'likelihood_score': 5,
                'affected_data_types': ['Camera Feed', 'GPS Location', 'Audio Recordings']
            },
            {
                'name': 'Third-Party Data Sharing',
                'category': 'third_party_sharing',
                'description': 'Data shared with third parties without proper consent',
                'risk_level': 'medium',
                'impact_score': 6,
                'likelihood_score': 7,
                'affected_data_types': ['Driving Behavior', 'Passenger Count']
            },
            {
                'name': 'Surveillance and Monitoring',
                'category': 'surveillance',
                'description': 'Continuous monitoring of passengers and surroundings',
                'risk_level': 'high',
                'impact_score': 7,
                'likelihood_score': 8,
                'affected_data_types': ['Camera Feed', 'Audio Recordings', 'GPS Location']
            }
        ]
        
        risks = []
        for data in risks_data:
            risk, created = PrivacyRisk.objects.get_or_create(
                name=data['name'],
                defaults={
                    'category': data['category'],
                    'description': data['description'],
                    'risk_level': data['risk_level'],
                    'impact_score': data['impact_score'],
                    'likelihood_score': data['likelihood_score']
                }
            )
            if created:
                # Add affected data types
                for data_type_name in data['affected_data_types']:
                    data_type = DataType.objects.get(name=data_type_name)
                    risk.affected_data_types.add(data_type)
            risks.append(risk)
        
        return risks

    def create_mitigation_strategies(self, privacy_risks, data_types):
        strategies_data = [
            {
                'name': 'Differential Privacy for Location Data',
                'strategy_type': 'differential_privacy',
                'description': 'Apply differential privacy techniques to location data to prevent re-identification',
                'implementation_guidelines': 'Add calibrated noise to GPS coordinates and implement k-anonymity',
                'effectiveness_score': 85,
                'cost_level': 'medium',
                'implementation_complexity': 'high',
                'applicable_risks': ['Location Tracking and Profiling'],
                'applicable_data_types': ['GPS Location']
            },
            {
                'name': 'End-to-End Encryption',
                'strategy_type': 'encryption',
                'description': 'Encrypt all sensitive data in transit and at rest',
                'implementation_guidelines': 'Use AES-256 encryption for data at rest and TLS 1.3 for data in transit',
                'effectiveness_score': 90,
                'cost_level': 'low',
                'implementation_complexity': 'medium',
                'applicable_risks': ['Data Breach and Unauthorized Access'],
                'applicable_data_types': ['Camera Feed', 'Audio Recordings', 'GPS Location']
            },
            {
                'name': 'Data Anonymization Pipeline',
                'strategy_type': 'anonymization',
                'description': 'Automatically anonymize personal data before storage',
                'implementation_guidelines': 'Remove PII, hash identifiers, and apply data masking techniques',
                'effectiveness_score': 75,
                'cost_level': 'medium',
                'implementation_complexity': 'medium',
                'applicable_risks': ['Facial Recognition and Biometric Data', 'Third-Party Data Sharing'],
                'applicable_data_types': ['Camera Feed', 'Audio Recordings', 'Driving Behavior']
            },
            {
                'name': 'Consent Management System',
                'strategy_type': 'consent_management',
                'description': 'Implement granular consent management for data collection',
                'implementation_guidelines': 'Provide clear opt-in/opt-out mechanisms and consent withdrawal options',
                'effectiveness_score': 80,
                'cost_level': 'low',
                'implementation_complexity': 'low',
                'applicable_risks': ['Third-Party Data Sharing', 'Surveillance and Monitoring'],
                'applicable_data_types': ['Camera Feed', 'Audio Recordings', 'GPS Location']
            },
            {
                'name': 'Federated Learning Architecture',
                'strategy_type': 'federated_learning',
                'description': 'Process data locally without centralizing sensitive information',
                'implementation_guidelines': 'Implement on-device ML models and federated learning protocols',
                'effectiveness_score': 88,
                'cost_level': 'high',
                'implementation_complexity': 'high',
                'applicable_risks': ['Data Breach and Unauthorized Access', 'Third-Party Data Sharing'],
                'applicable_data_types': ['Driving Behavior', 'Lidar Data', 'Radar Data']
            }
        ]
        
        strategies = []
        for data in strategies_data:
            strategy, created = MitigationStrategy.objects.get_or_create(
                name=data['name'],
                defaults={
                    'strategy_type': data['strategy_type'],
                    'description': data['description'],
                    'implementation_guidelines': data['implementation_guidelines'],
                    'effectiveness_score': data['effectiveness_score'],
                    'cost_level': data['cost_level'],
                    'implementation_complexity': data['implementation_complexity']
                }
            )
            if created:
                # Add applicable risks and data types
                for risk_name in data['applicable_risks']:
                    risk = PrivacyRisk.objects.get(name=risk_name)
                    strategy.applicable_risks.add(risk)
                for data_type_name in data['applicable_data_types']:
                    data_type = DataType.objects.get(name=data_type_name)
                    strategy.applicable_data_types.add(data_type)
            strategies.append(strategy)
        
        return strategies

    def create_privacy_controls(self, data_types):
        controls_data = [
            {
                'name': 'Access Control Matrix',
                'control_type': 'technical',
                'category': 'access_control',
                'description': 'Role-based access control for data access',
                'implementation_guidelines': 'Implement RBAC with principle of least privilege',
                'effectiveness_rating': 4,
                'cost_rating': 2,
                'complexity_rating': 3,
                'applicable_data_types': ['Camera Feed', 'Audio Recordings', 'GPS Location']
            },
            {
                'name': 'Data Retention Policy Enforcement',
                'control_type': 'administrative',
                'category': 'data_retention',
                'description': 'Automated data deletion based on retention policies',
                'implementation_guidelines': 'Implement automated deletion workflows and audit trails',
                'effectiveness_rating': 5,
                'cost_rating': 1,
                'complexity_rating': 2,
                'applicable_data_types': ['Camera Feed', 'Audio Recordings', 'GPS Location', 'Driving Behavior']
            },
            {
                'name': 'Audit Logging System',
                'control_type': 'technical',
                'category': 'audit_logging',
                'description': 'Comprehensive logging of all data access and modifications',
                'implementation_guidelines': 'Log all data access with immutable audit trails',
                'effectiveness_rating': 4,
                'cost_rating': 2,
                'complexity_rating': 3,
                'applicable_data_types': ['Camera Feed', 'Audio Recordings', 'GPS Location', 'Driving Behavior']
            }
        ]
        
        controls = []
        for data in controls_data:
            control, created = PrivacyControl.objects.get_or_create(
                name=data['name'],
                defaults={
                    'control_type': data['control_type'],
                    'category': data['category'],
                    'description': data['description'],
                    'implementation_guidelines': data['implementation_guidelines'],
                    'effectiveness_rating': data['effectiveness_rating'],
                    'cost_rating': data['cost_rating'],
                    'complexity_rating': data['complexity_rating']
                }
            )
            if created:
                for data_type_name in data['applicable_data_types']:
                    data_type = DataType.objects.get(name=data_type_name)
                    control.applicable_data_types.add(data_type)
            controls.append(control)
        
        return controls

    def create_compliance_frameworks(self):
        frameworks_data = [
            {
                'name': 'GDPR Compliance Framework',
                'framework_type': 'gdpr',
                'version': '1.0',
                'description': 'General Data Protection Regulation compliance framework',
                'applicable_regions': ['EU', 'EEA'],
                'requirements': {
                    'lawful_basis': True,
                    'consent_management': True,
                    'data_subject_rights': True,
                    'privacy_by_design': True,
                    'data_protection_impact_assessment': True
                }
            },
            {
                'name': 'CCPA Compliance Framework',
                'framework_type': 'ccpa',
                'version': '1.0',
                'description': 'California Consumer Privacy Act compliance framework',
                'applicable_regions': ['California'],
                'requirements': {
                    'consumer_rights': True,
                    'opt_out_mechanisms': True,
                    'data_disclosure': True,
                    'non_discrimination': True
                }
            }
        ]
        
        frameworks = []
        for data in frameworks_data:
            framework, created = ComplianceFramework.objects.get_or_create(
                name=data['name'],
                defaults=data
            )
            frameworks.append(framework)
        
        return frameworks

    def create_risk_assessments(self, vehicles, privacy_risks):
        admin_user = User.objects.get(username='admin')
        
        for vehicle in vehicles:
            # Create a risk assessment for each vehicle
            assessment = RiskAssessment.objects.create(
                vehicle=vehicle,
                assessor=admin_user,
                overall_risk_score=random.uniform(30, 80),
                status='completed',
                notes=f'Comprehensive risk assessment for {vehicle.vehicle_id}'
            )
            
            # Create assessment details for each privacy risk
            for risk in privacy_risks:
                RiskAssessmentDetail.objects.create(
                    assessment=assessment,
                    privacy_risk=risk,
                    current_risk_score=random.uniform(20, 90),
                    mitigation_effectiveness=random.uniform(0, 80),
                    residual_risk_score=random.uniform(10, 70),
                    evidence=f'Evidence for {risk.name} in {vehicle.vehicle_id}',
                    recommendations=f'Recommendations for mitigating {risk.name}'
                )

    def create_data_collection_events(self, vehicles, data_types):
        for vehicle in vehicles:
            for _ in range(random.randint(5, 15)):
                data_type = random.choice(data_types)
                DataCollectionEvent.objects.create(
                    vehicle=vehicle,
                    data_type=data_type,
                    event_type=random.choice(['automatic', 'manual', 'emergency']),
                    timestamp=timezone.now() - timedelta(days=random.randint(0, 30)),
                    location_lat=random.uniform(37.0, 38.0),
                    location_lng=random.uniform(-122.5, -121.5),
                    data_volume_mb=random.uniform(1, 100),
                    collection_purpose=f'Data collection for {data_type.name}',
                    consent_obtained=random.choice([True, False])
                )

    def create_risk_alerts(self, vehicles):
        admin_user = User.objects.get(username='admin')
        alert_types = ['high_risk', 'data_breach', 'unauthorized_access', 'policy_violation']
        
        for vehicle in vehicles:
            for _ in range(random.randint(1, 5)):
                RiskAlert.objects.create(
                    vehicle=vehicle,
                    alert_type=random.choice(alert_types),
                    title=f'Risk Alert for {vehicle.vehicle_id}',
                    description=f'Description of risk alert for {vehicle.vehicle_id}',
                    risk_score=random.uniform(60, 95),
                    status=random.choice(['active', 'acknowledged', 'resolved']),
                    created_by=admin_user
                )

    def create_mitigation_implementations(self, vehicles, mitigation_strategies):
        admin_user = User.objects.get(username='admin')
        statuses = ['planned', 'in_progress', 'implemented', 'active']
        
        for vehicle in vehicles:
            for strategy in random.sample(mitigation_strategies, random.randint(2, 4)):
                MitigationImplementation.objects.create(
                    vehicle=vehicle,
                    strategy=strategy,
                    status=random.choice(statuses),
                    implementation_date=timezone.now() - timedelta(days=random.randint(0, 60)),
                    effectiveness_achieved=random.uniform(50, 95),
                    cost_incurred=random.uniform(1000, 50000),
                    implementation_notes=f'Implementation notes for {strategy.name}',
                    implemented_by=admin_user
                )

    def create_control_implementations(self, vehicles, privacy_controls):
        admin_user = User.objects.get(username='admin')
        statuses = ['planned', 'implemented', 'active', 'maintenance']
        
        for vehicle in vehicles:
            for control in random.sample(privacy_controls, random.randint(1, 3)):
                ControlImplementation.objects.create(
                    vehicle=vehicle,
                    control=control,
                    status=random.choice(statuses),
                    implementation_date=timezone.now() - timedelta(days=random.randint(0, 90)),
                    effectiveness_achieved=random.uniform(60, 90),
                    cost_incurred=random.uniform(500, 20000),
                    implementation_notes=f'Control implementation for {control.name}',
                    implemented_by=admin_user
                )

    def create_consent_records(self, vehicles, data_types):
        for vehicle in vehicles:
            for _ in range(random.randint(10, 30)):
                ConsentRecord.objects.create(
                    vehicle=vehicle,
                    user_identifier=f'user_{random.randint(1000, 9999)}',
                    consent_type=random.choice(['explicit', 'implied', 'opt_in']),
                    status=random.choice(['active', 'withdrawn', 'expired']),
                    purpose=f'Data processing purpose for {vehicle.vehicle_id}',
                    granted_at=timezone.now() - timedelta(days=random.randint(0, 365)),
                    consent_method=random.choice(['mobile_app', 'web_interface', 'in_vehicle'])
                )

    def create_dashboard_widgets(self):
        widgets_data = [
            {'name': 'Risk Score Gauge', 'widget_type': 'risk_score', 'title': 'Overall Risk Score'},
            {'name': 'Risk Trend Chart', 'widget_type': 'risk_trend', 'title': 'Risk Trends Over Time'},
            {'name': 'Alerts Summary', 'widget_type': 'alerts_summary', 'title': 'Active Alerts'},
            {'name': 'Mitigation Status', 'widget_type': 'mitigation_status', 'title': 'Mitigation Implementation Status'},
            {'name': 'Compliance Status', 'widget_type': 'compliance_status', 'title': 'Compliance Overview'},
            {'name': 'Data Flow Diagram', 'widget_type': 'data_flow', 'title': 'Data Flow Visualization'},
            {'name': 'Privacy Controls', 'widget_type': 'privacy_controls', 'title': 'Privacy Controls Status'},
            {'name': 'Consent Metrics', 'widget_type': 'consent_metrics', 'title': 'Consent Management Metrics'},
        ]
        
        for data in widgets_data:
            DashboardWidget.objects.get_or_create(
                name=data['name'],
                defaults={
                    'widget_type': data['widget_type'],
                    'title': data['title'],
                    'description': f'Widget for {data["title"]}',
                    'width': 4,
                    'height': 3
                }
            )

    def create_user_preferences(self):
        admin_user = User.objects.get(username='admin')
        UserPreference.objects.get_or_create(
            user=admin_user,
            defaults={
                'theme': 'light',
                'language': 'en',
                'timezone': 'UTC',
                'date_format': 'YYYY-MM-DD',
                'number_format': 'en-US',
                'chart_colors': ['#3B82F6', '#EF4444', '#10B981', '#F59E0B', '#8B5CF6'],
                'notification_settings': {
                    'email_alerts': True,
                    'risk_threshold': 70,
                    'compliance_violations': True
                }
            }
        )
