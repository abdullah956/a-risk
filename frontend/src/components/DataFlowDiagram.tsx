import React from 'react';
import {
  Box,
  Typography,
  Paper,
  Chip,
  Grid,
} from '@mui/material';
import {
  CloudUpload,
  Security,
  Storage,
  Analytics,
} from '@mui/icons-material';

const DataFlowDiagram: React.FC = () => {
  const dataFlowSteps = [
    {
      id: 1,
      title: 'Data Collection',
      description: 'Sensors, cameras, GPS',
      icon: <CloudUpload color="primary" />,
      color: '#3b82f6',
    },
    {
      id: 2,
      title: 'Privacy Controls',
      description: 'Encryption, anonymization',
      icon: <Security color="warning" />,
      color: '#f59e0b',
    },
    {
      id: 3,
      title: 'Secure Storage',
      description: 'Encrypted data storage',
      icon: <Storage color="success" />,
      color: '#10b981',
    },
    {
      id: 4,
      title: 'Risk Analysis',
      description: 'AI-powered risk assessment',
      icon: <Analytics color="error" />,
      color: '#ef4444',
    },
  ];

  return (
    <Box>
      <Grid container spacing={2}>
        {dataFlowSteps.map((step, index) => (
          <Grid item xs={6} key={step.id}>
            <Paper
              elevation={2}
              sx={{
                p: 2,
                textAlign: 'center',
                border: `2px solid ${step.color}`,
                borderRadius: 2,
                position: 'relative',
                '&::after': index < dataFlowSteps.length - 1 ? {
                  content: '""',
                  position: 'absolute',
                  top: '50%',
                  right: '-16px',
                  width: '16px',
                  height: '2px',
                  backgroundColor: step.color,
                  transform: 'translateY(-50%)',
                } : {},
              }}
            >
              <Box sx={{ color: step.color, mb: 1 }}>
                {step.icon}
              </Box>
              <Typography variant="subtitle2" fontWeight="bold" gutterBottom>
                {step.title}
              </Typography>
              <Typography variant="caption" color="text.secondary">
                {step.description}
              </Typography>
            </Paper>
          </Grid>
        ))}
      </Grid>

      <Box sx={{ mt: 3, p: 2, backgroundColor: '#f8fafc', borderRadius: 2 }}>
        <Typography variant="subtitle2" gutterBottom>
          Data Flow Summary
        </Typography>
        <Box display="flex" flexWrap="wrap" gap={1}>
          <Chip label="Real-time Processing" size="small" color="primary" />
          <Chip label="Privacy by Design" size="small" color="warning" />
          <Chip label="Encrypted Storage" size="small" color="success" />
          <Chip label="Risk Monitoring" size="small" color="error" />
        </Box>
      </Box>
    </Box>
  );
};

export default DataFlowDiagram;
