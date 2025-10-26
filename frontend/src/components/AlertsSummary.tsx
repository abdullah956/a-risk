import React from 'react';
import {
  List,
  ListItem,
  ListItemText,
  ListItemIcon,
  Chip,
  Box,
  Typography,
} from '@mui/material';
import {
  Warning as WarningIcon,
  Error as ErrorIcon,
  Info as InfoIcon,
} from '@mui/icons-material';

interface Alert {
  id: string;
  title: string;
  alert_type: string;
  priority: string;
  risk_score: number;
  created_at: string;
  status: string;
}

interface AlertsSummaryProps {
  alerts: Alert[];
}

const AlertsSummary: React.FC<AlertsSummaryProps> = ({ alerts }) => {
  const getPriorityColor = (priority: string) => {
    switch (priority) {
      case 'critical':
        return 'error';
      case 'high':
        return 'warning';
      case 'medium':
        return 'info';
      default:
        return 'default';
    }
  };

  const getAlertIcon = (alertType: string) => {
    switch (alertType) {
      case 'high_risk':
      case 'data_breach':
        return <ErrorIcon color="error" />;
      case 'policy_violation':
        return <WarningIcon color="warning" />;
      default:
        return <InfoIcon color="info" />;
    }
  };

  // Mock data for demonstration
  const mockAlerts: Alert[] = [
    {
      id: '1',
      title: 'High Risk Detected - AV001',
      alert_type: 'high_risk',
      priority: 'high',
      risk_score: 85,
      created_at: '2024-01-07T10:30:00Z',
      status: 'active',
    },
    {
      id: '2',
      title: 'Potential Data Breach - AV002',
      alert_type: 'data_breach',
      priority: 'critical',
      risk_score: 92,
      created_at: '2024-01-07T09:15:00Z',
      status: 'active',
    },
    {
      id: '3',
      title: 'Policy Violation - AV003',
      alert_type: 'policy_violation',
      priority: 'medium',
      risk_score: 65,
      created_at: '2024-01-07T08:45:00Z',
      status: 'acknowledged',
    },
  ];

  const displayAlerts = alerts.length > 0 ? alerts.slice(0, 5) : mockAlerts;

  return (
    <Box>
      {displayAlerts.length === 0 ? (
        <Typography color="text.secondary" sx={{ textAlign: 'center', mt: 2 }}>
          No recent alerts
        </Typography>
      ) : (
        <List>
          {displayAlerts.map((alert) => (
            <ListItem key={alert.id} divider>
              <ListItemIcon>
                {getAlertIcon(alert.alert_type)}
              </ListItemIcon>
              <ListItemText
                primary={
                  <Box display="flex" alignItems="center" gap={1}>
                    <Typography variant="body2" sx={{ flexGrow: 1 }}>
                      {alert.title}
                    </Typography>
                    <Chip
                      label={alert.priority}
                      color={getPriorityColor(alert.priority) as any}
                      size="small"
                    />
                  </Box>
                }
                secondary={
                  <Box>
                    <Typography variant="caption" color="text.secondary">
                      Risk Score: {alert.risk_score}% • {new Date(alert.created_at).toLocaleDateString()}
                    </Typography>
                  </Box>
                }
              />
            </ListItem>
          ))}
        </List>
      )}
    </Box>
  );
};

export default AlertsSummary;
