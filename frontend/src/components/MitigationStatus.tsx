import React from 'react';
import {
  Box,
  Typography,
  LinearProgress,
  Chip,
  Grid,
} from '@mui/material';

interface MitigationStatusProps {
  effectiveness: number;
}

const MitigationStatus: React.FC<MitigationStatusProps> = ({ effectiveness }) => {
  const getEffectivenessColor = (score: number) => {
    if (score >= 80) return 'success';
    if (score >= 60) return 'warning';
    return 'error';
  };

  const getEffectivenessLabel = (score: number) => {
    if (score >= 80) return 'Excellent';
    if (score >= 60) return 'Good';
    if (score >= 40) return 'Fair';
    return 'Poor';
  };

  // Mock mitigation data
  const mitigationData = [
    { name: 'Data Encryption', status: 'implemented', effectiveness: 95 },
    { name: 'Access Control', status: 'implemented', effectiveness: 88 },
    { name: 'Anonymization', status: 'in_progress', effectiveness: 65 },
    { name: 'Consent Management', status: 'planned', effectiveness: 0 },
    { name: 'Audit Logging', status: 'implemented', effectiveness: 92 },
  ];

  return (
    <Box>
      <Box sx={{ mb: 3 }}>
        <Box display="flex" justifyContent="space-between" alignItems="center" mb={1}>
          <Typography variant="body2" color="text.secondary">
            Overall Effectiveness
          </Typography>
          <Typography variant="h6" component="span">
            {effectiveness.toFixed(1)}%
          </Typography>
        </Box>
        <LinearProgress
          variant="determinate"
          value={effectiveness}
          color={getEffectivenessColor(effectiveness) as any}
          sx={{ height: 8, borderRadius: 4 }}
        />
        <Typography variant="caption" color="text.secondary" sx={{ mt: 1, display: 'block' }}>
          {getEffectivenessLabel(effectiveness)}
        </Typography>
      </Box>

      <Box>
        <Typography variant="subtitle2" gutterBottom>
          Mitigation Strategies
        </Typography>
        <Grid container spacing={1}>
          {mitigationData.map((item, index) => (
            <Grid item xs={12} key={index}>
              <Box display="flex" alignItems="center" justifyContent="space-between" mb={1}>
                <Typography variant="body2" sx={{ flexGrow: 1 }}>
                  {item.name}
                </Typography>
                <Box display="flex" alignItems="center" gap={1}>
                  <Typography variant="caption" color="text.secondary">
                    {item.effectiveness}%
                  </Typography>
                  <Chip
                    label={item.status.replace('_', ' ')}
                    size="small"
                    color={
                      item.status === 'implemented' ? 'success' :
                      item.status === 'in_progress' ? 'warning' : 'default'
                    }
                  />
                </Box>
              </Box>
              <LinearProgress
                variant="determinate"
                value={item.effectiveness}
                color={getEffectivenessColor(item.effectiveness) as any}
                sx={{ height: 4, borderRadius: 2 }}
              />
            </Grid>
          ))}
        </Grid>
      </Box>
    </Box>
  );
};

export default MitigationStatus;
