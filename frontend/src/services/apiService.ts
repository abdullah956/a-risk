import axios from 'axios';

const API_BASE_URL = 'http://localhost:8000/api';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Request interceptor to add auth token if available
api.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem('authToken');
    if (token) {
      config.headers.Authorization = `Token ${token}`;
    }
    return config;
  },
  (error) => {
    return Promise.reject(error);
  }
);

// Response interceptor for error handling
api.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response?.status === 401) {
      // Handle unauthorized access
      localStorage.removeItem('authToken');
      window.location.href = '/login';
    }
    return Promise.reject(error);
  }
);

export const apiService = {
  // Dashboard data
  getDashboardData: async () => {
    const response = await api.get('/dashboard/metrics/latest_metrics/');
    return response.data;
  },

  // Risk Assessment
  getVehicles: async () => {
    const response = await api.get('/risk/vehicles/');
    return response.data;
  },

  getRiskAssessments: async () => {
    const response = await api.get('/risk/assessments/');
    return response.data;
  },

  getRiskTrends: async (days = 30) => {
    const response = await api.get(`/risk/assessments/risk_trends/?days=${days}`);
    return response.data;
  },

  getVehicleRiskSummary: async (vehicleId: string) => {
    const response = await api.get(`/risk/vehicles/${vehicleId}/risk_summary/`);
    return response.data;
  },

  // Alerts
  getAlerts: async () => {
    const response = await api.get('/risk/alerts/');
    return response.data;
  },

  getAlertSummary: async () => {
    const response = await api.get('/risk/alerts/summary/');
    return response.data;
  },

  // Mitigation Strategies
  getMitigationStrategies: async () => {
    const response = await api.get('/mitigation/strategies/');
    return response.data;
  },

  getMitigationImplementations: async () => {
    const response = await api.get('/mitigation/implementations/');
    return response.data;
  },

  getMitigationRecommendations: async (vehicleId?: string) => {
    const url = vehicleId 
      ? `/mitigation/recommendations/?vehicle_id=${vehicleId}`
      : '/mitigation/recommendations/';
    const response = await api.get(url);
    return response.data;
  },

  // Privacy Controls
  getPrivacyControls: async () => {
    const response = await api.get('/privacy/controls/');
    return response.data;
  },

  getControlImplementations: async () => {
    const response = await api.get('/privacy/control-implementations/');
    return response.data;
  },

  getConsentRecords: async () => {
    const response = await api.get('/privacy/consent-records/');
    return response.data;
  },

  // Compliance
  getComplianceFrameworks: async () => {
    const response = await api.get('/mitigation/frameworks/');
    return response.data;
  },

  getComplianceAssessments: async () => {
    const response = await api.get('/mitigation/assessments/');
    return response.data;
  },

  getComplianceSummary: async () => {
    const response = await api.get('/mitigation/assessments/compliance_summary/');
    return response.data;
  },

  // Data Collection Events
  getDataCollectionEvents: async () => {
    const response = await api.get('/risk/data-events/');
    return response.data;
  },

  // Privacy Impact Assessments
  getPrivacyImpactAssessments: async () => {
    const response = await api.get('/privacy/privacy-impact-assessments/');
    return response.data;
  },

  // Audit Logs
  getAuditLogs: async () => {
    const response = await api.get('/privacy/audit-logs/');
    return response.data;
  },

  getActivitySummary: async (vehicleId?: string, days = 7) => {
    const url = vehicleId 
      ? `/privacy/audit-logs/activity_summary/?vehicle_id=${vehicleId}&days=${days}`
      : `/privacy/audit-logs/activity_summary/?days=${days}`;
    const response = await api.get(url);
    return response.data;
  },

  // Reports
  getReportTemplates: async () => {
    const response = await api.get('/dashboard/report-templates/');
    return response.data;
  },

  getGeneratedReports: async () => {
    const response = await api.get('/dashboard/generated-reports/');
    return response.data;
  },

  // User Preferences
  getUserPreferences: async () => {
    const response = await api.get('/dashboard/preferences/');
    return response.data;
  },

  updateUserPreferences: async (preferences: any) => {
    const response = await api.patch('/dashboard/preferences/', preferences);
    return response.data;
  },
};

export default api;
