import React from 'react';
import {
  Box,
  Typography,
  LinearProgress,
  Chip,
  Grid,
  Card,
  CardContent,
} from '@mui/material';
import {
  CheckCircle,
  Warning,
  Error,
} from '@mui/icons-material';

interface ComplianceStatusProps {
  score: number;
}

const ComplianceStatus: React.FC<ComplianceStatusProps> = ({ score }) => {
  const getComplianceColor = (score: number) => {
    if (score >= 90) return 'success';
    if (score >= 70) return 'warning';
    return 'error';
  };

  const getComplianceLabel = (score: number) => {
    if (score >= 90) return 'Compliant';
    if (score >= 70) return 'Partially Compliant';
    return 'Non-Compliant';
  };

  // Mock compliance data
  const complianceFrameworks = [
    { name: 'GDPR', score: 95, status: 'compliant' },
    { name: 'CCPA', score: 88, status: 'compliant' },
    { name: 'ISO 27001', score: 72, status: 'partial' },
    { name: 'NIST Privacy', score: 65, status: 'non_compliant' },
  ];

  const getStatusIcon = (status: string) => {
    switch (status) {
      case 'compliant':
        return <CheckCircle color="success" />;
      case 'partial':
        return <Warning color="warning" />;
      default:
        return <Error color="error" />;
    }
  };

  const getStatusColor = (status: string) => {
    switch (status) {
      case 'compliant':
        return 'success';
      case 'partial':
        return 'warning';
      default:
        return 'error';
    }
  };

  return (
    <Box>
      <Box sx={{ mb: 3 }}>
        <Box display="flex" justifyContent="space-between" alignItems="center" mb={1}>
          <Typography variant="body2" color="text.secondary">
            Overall Compliance
          </Typography>
          <Typography variant="h6" component="span">
            {score.toFixed(1)}%
          </Typography>
        </Box>
        <LinearProgress
          variant="determinate"
          value={score}
          color={getComplianceColor(score) as any}
          sx={{ height: 8, borderRadius: 4 }}
        />
        <Typography variant="caption" color="text.secondary" sx={{ mt: 1, display: 'block' }}>
          {getComplianceLabel(score)}
        </Typography>
      </Box>

      <Box>
        <Typography variant="subtitle2" gutterBottom>
          Compliance Frameworks
        </Typography>
        <Grid container spacing={1}>
          {complianceFrameworks.map((framework, index) => (
            <Grid item xs={12} key={index}>
              <Card variant="outlined" sx={{ p: 1 }}>
                <CardContent sx={{ p: 1, '&:last-child': { pb: 1 } }}>
                  <Box display="flex" alignItems="center" justifyContent="space-between" mb={1}>
                    <Box display="flex" alignItems="center" gap={1}>
                      {getStatusIcon(framework.status)}
                      <Typography variant="body2" fontWeight="medium">
                        {framework.name}
                      </Typography>
                    </Box>
                    <Box display="flex" alignItems="center" gap={1}>
                      <Typography variant="caption" color="text.secondary">
                        {framework.score}%
                      </Typography>
                      <Chip
                        label={framework.status.replace('_', ' ')}
                        size="small"
                        color={getStatusColor(framework.status) as any}
                      />
                    </Box>
                  </Box>
                  <LinearProgress
                    variant="determinate"
                    value={framework.score}
                    color={getComplianceColor(framework.score) as any}
                    sx={{ height: 4, borderRadius: 2 }}
                  />
                </CardContent>
              </Card>
            </Grid>
          ))}
        </Grid>
      </Box>
    </Box>
  );
};

export default ComplianceStatus;
