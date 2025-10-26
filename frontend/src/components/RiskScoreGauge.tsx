import React from 'react';
import { Box, Typography, LinearProgress } from '@mui/material';

interface RiskScoreGaugeProps {
  value: number;
  max?: number;
}

const RiskScoreGauge: React.FC<RiskScoreGaugeProps> = ({ value, max = 100 }) => {
  const getColor = (score: number) => {
    if (score >= 80) return '#ef4444'; // Red
    if (score >= 60) return '#f59e0b'; // Orange
    if (score >= 40) return '#eab308'; // Yellow
    return '#10b981'; // Green
  };

  const getRiskLevel = (score: number) => {
    if (score >= 80) return 'Critical';
    if (score >= 60) return 'High';
    if (score >= 40) return 'Medium';
    return 'Low';
  };

  const percentage = (value / max) * 100;
  const color = getColor(value);
  const riskLevel = getRiskLevel(value);

  return (
    <Box sx={{ textAlign: 'center', mt: 2 }}>
      <Typography variant="h2" component="div" sx={{ color, fontWeight: 'bold' }}>
        {value.toFixed(1)}
      </Typography>
      <Typography variant="h6" color="text.secondary" sx={{ mb: 2 }}>
        {riskLevel} Risk
      </Typography>
      
      <Box sx={{ width: '100%', mb: 2 }}>
        <LinearProgress
          variant="determinate"
          value={percentage}
          sx={{
            height: 20,
            borderRadius: 10,
            backgroundColor: '#e5e7eb',
            '& .MuiLinearProgress-bar': {
              backgroundColor: color,
              borderRadius: 10,
            },
          }}
        />
      </Box>

      <Box sx={{ display: 'flex', justifyContent: 'space-between', mt: 1 }}>
        <Typography variant="body2" color="text.secondary">
          0
        </Typography>
        <Typography variant="body2" color="text.secondary">
          {max}
        </Typography>
      </Box>
    </Box>
  );
};

export default RiskScoreGauge;
