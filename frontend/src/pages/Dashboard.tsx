import React, { useState, useEffect } from 'react';
import {
  Grid,
  Paper,
  Typography,
  Box,
  Card,
  CardContent,
  Chip,
  Alert,
  CircularProgress,
} from '@mui/material';
import {
  TrendingUp,
  Security,
  Warning,
  CheckCircle,
} from '@mui/icons-material';
import RiskScoreGauge from '../components/RiskScoreGauge';
import RiskTrendChart from '../components/RiskTrendChart';
import AlertsSummary from '../components/AlertsSummary';
import MitigationStatus from '../components/MitigationStatus';
import ComplianceStatus from '../components/ComplianceStatus';
import DataFlowDiagram from '../components/DataFlowDiagram';
import { apiService } from '../services/apiService';

interface DashboardData {
  overallRiskScore: number;
  totalVehicles: number;
  activeAlerts: number;
  mitigationEffectiveness: number;
  complianceScore: number;
  recentAlerts: any[];
  riskTrends: any[];
}

const Dashboard: React.FC = () => {
  const [dashboardData, setDashboardData] = useState<DashboardData | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    fetchDashboardData();
  }, []);

  const fetchDashboardData = async () => {
    try {
      setLoading(true);
      const data = await apiService.getDashboardData();
      setDashboardData(data);
    } catch (err) {
      setError('Failed to load dashboard data');
      console.error('Error fetching dashboard data:', err);
    } finally {
      setLoading(false);
    }
  };

  if (loading) {
    return (
      <Box display="flex" justifyContent="center" alignItems="center" minHeight="400px">
        <CircularProgress />
      </Box>
    );
  }

  if (error) {
    return (
      <Alert severity="error" sx={{ mb: 2 }}>
        {error}
      </Alert>
    );
  }

  if (!dashboardData) {
    return null;
  }

  return (
    <Box>
      <Typography variant="h4" gutterBottom>
        Privacy Risk Mitigation Dashboard
      </Typography>
      <Typography variant="body1" color="text.secondary" sx={{ mb: 3 }}>
        Monitor and manage privacy risks across your autonomous vehicle fleet
      </Typography>

      {/* Key Metrics Cards */}
      <Grid container spacing={3} sx={{ mb: 3 }}>
        <Grid item xs={12} sm={6} md={3}>
          <Card>
            <CardContent>
              <Box display="flex" alignItems="center" justifyContent="space-between">
                <Box>
                  <Typography color="text.secondary" gutterBottom>
                    Overall Risk Score
                  </Typography>
                  <Typography variant="h4" component="div">
                    {dashboardData.overallRiskScore.toFixed(1)}
                  </Typography>
                </Box>
                <TrendingUp color="primary" sx={{ fontSize: 40 }} />
              </Box>
            </CardContent>
          </Card>
        </Grid>

        <Grid item xs={12} sm={6} md={3}>
          <Card>
            <CardContent>
              <Box display="flex" alignItems="center" justifyContent="space-between">
                <Box>
                  <Typography color="text.secondary" gutterBottom>
                    Total Vehicles
                  </Typography>
                  <Typography variant="h4" component="div">
                    {dashboardData.totalVehicles}
                  </Typography>
                </Box>
                <Security color="primary" sx={{ fontSize: 40 }} />
              </Box>
            </CardContent>
          </Card>
        </Grid>

        <Grid item xs={12} sm={6} md={3}>
          <Card>
            <CardContent>
              <Box display="flex" alignItems="center" justifyContent="space-between">
                <Box>
                  <Typography color="text.secondary" gutterBottom>
                    Active Alerts
                  </Typography>
                  <Typography variant="h4" component="div">
                    {dashboardData.activeAlerts}
                  </Typography>
                </Box>
                <Warning color="error" sx={{ fontSize: 40 }} />
              </Box>
            </CardContent>
          </Card>
        </Grid>

        <Grid item xs={12} sm={6} md={3}>
          <Card>
            <CardContent>
              <Box display="flex" alignItems="center" justifyContent="space-between">
                <Box>
                  <Typography color="text.secondary" gutterBottom>
                    Compliance Score
                  </Typography>
                  <Typography variant="h4" component="div">
                    {dashboardData.complianceScore.toFixed(1)}%
                  </Typography>
                </Box>
                <CheckCircle color="success" sx={{ fontSize: 40 }} />
              </Box>
            </CardContent>
          </Card>
        </Grid>
      </Grid>

      {/* Main Dashboard Grid */}
      <Grid container spacing={3}>
        {/* Risk Score Gauge */}
        <Grid item xs={12} md={4}>
          <Paper sx={{ p: 2, height: 400 }}>
            <Typography variant="h6" gutterBottom>
              Risk Score Overview
            </Typography>
            <RiskScoreGauge value={dashboardData.overallRiskScore} />
          </Paper>
        </Grid>

        {/* Risk Trend Chart */}
        <Grid item xs={12} md={8}>
          <Paper sx={{ p: 2, height: 400 }}>
            <Typography variant="h6" gutterBottom>
              Risk Trends Over Time
            </Typography>
            <RiskTrendChart data={dashboardData.riskTrends} />
          </Paper>
        </Grid>

        {/* Alerts Summary */}
        <Grid item xs={12} md={6}>
          <Paper sx={{ p: 2, height: 300 }}>
            <Typography variant="h6" gutterBottom>
              Recent Alerts
            </Typography>
            <AlertsSummary alerts={dashboardData.recentAlerts} />
          </Paper>
        </Grid>

        {/* Mitigation Status */}
        <Grid item xs={12} md={6}>
          <Paper sx={{ p: 2, height: 300 }}>
            <Typography variant="h6" gutterBottom>
              Mitigation Status
            </Typography>
            <MitigationStatus effectiveness={dashboardData.mitigationEffectiveness} />
          </Paper>
        </Grid>

        {/* Compliance Status */}
        <Grid item xs={12} md={6}>
          <Paper sx={{ p: 2, height: 300 }}>
            <Typography variant="h6" gutterBottom>
              Compliance Overview
            </Typography>
            <ComplianceStatus score={dashboardData.complianceScore} />
          </Paper>
        </Grid>

        {/* Data Flow Diagram */}
        <Grid item xs={12} md={6}>
          <Paper sx={{ p: 2, height: 300 }}>
            <Typography variant="h6" gutterBottom>
              Data Flow Visualization
            </Typography>
            <DataFlowDiagram />
          </Paper>
        </Grid>
      </Grid>
    </Box>
  );
};

export default Dashboard;
