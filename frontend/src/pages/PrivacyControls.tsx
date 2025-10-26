import React, { useState, useEffect } from 'react';
import {
  Box,
  Typography,
  Card,
  CardContent,
  Grid,
  Chip,
  Table,
  TableBody,
  TableCell,
  TableContainer,
  TableHead,
  TableRow,
  Paper,
  LinearProgress,
} from '@mui/material';
import { apiService } from '../services/apiService';

interface PrivacyControl {
  id: string;
  name: string;
  control_type: string;
  category: string;
  description: string;
  effectiveness_rating: number;
  cost_rating: number;
  complexity_rating: number;
}

interface ControlImplementation {
  id: string;
  vehicle: string;
  control: PrivacyControl;
  status: string;
  effectiveness_achieved: number;
  implementation_date: string;
}

const PrivacyControls: React.FC = () => {
  const [controls, setControls] = useState<PrivacyControl[]>([]);
  const [implementations, setImplementations] = useState<ControlImplementation[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchData();
  }, []);

  const fetchData = async () => {
    try {
      setLoading(true);
      const [controlsData, implementationsData] = await Promise.all([
        apiService.getPrivacyControls(),
        apiService.getControlImplementations(),
      ]);
      setControls(controlsData.results || controlsData);
      setImplementations(implementationsData.results || implementationsData);
    } catch (error) {
      console.error('Error fetching data:', error);
    } finally {
      setLoading(false);
    }
  };

  const getControlTypeColor = (type: string) => {
    switch (type) {
      case 'technical': return 'primary';
      case 'administrative': return 'secondary';
      case 'physical': return 'warning';
      case 'legal': return 'error';
      default: return 'default';
    }
  };

  const getStatusColor = (status: string) => {
    switch (status) {
      case 'implemented':
      case 'active': return 'success';
      case 'in_progress': return 'warning';
      case 'planned': return 'info';
      default: return 'default';
    }
  };

  const getRatingColor = (rating: number) => {
    if (rating >= 4) return 'success';
    if (rating >= 3) return 'warning';
    return 'error';
  };

  return (
    <Box>
      <Typography variant="h4" gutterBottom>
        Privacy Controls
      </Typography>
      <Typography variant="body1" color="text.secondary" sx={{ mb: 3 }}>
        Manage privacy controls and their implementation across the vehicle fleet
      </Typography>

      <Grid container spacing={3}>
        {/* Summary Cards */}
        <Grid item xs={12} md={3}>
          <Card>
            <CardContent>
              <Typography color="text.secondary" gutterBottom>
                Total Controls
              </Typography>
              <Typography variant="h4">
                {controls.length}
              </Typography>
            </CardContent>
          </Card>
        </Grid>

        <Grid item xs={12} md={3}>
          <Card>
            <CardContent>
              <Typography color="text.secondary" gutterBottom>
                Implementations
              </Typography>
              <Typography variant="h4">
                {implementations.length}
              </Typography>
            </CardContent>
          </Card>
        </Grid>

        <Grid item xs={12} md={3}>
          <Card>
            <CardContent>
              <Typography color="text.secondary" gutterBottom>
                Active
              </Typography>
              <Typography variant="h4" color="success.main">
                {implementations.filter(i => i.status === 'active').length}
              </Typography>
            </CardContent>
          </Card>
        </Grid>

        <Grid item xs={12} md={3}>
          <Card>
            <CardContent>
              <Typography color="text.secondary" gutterBottom>
                Avg Effectiveness
              </Typography>
              <Typography variant="h4">
                {implementations.length > 0 
                  ? (implementations.reduce((sum, i) => sum + (i.effectiveness_achieved || 0), 0) / implementations.length).toFixed(1)
                  : '0'
                }%
              </Typography>
            </CardContent>
          </Card>
        </Grid>

        {/* Privacy Controls */}
        <Grid item xs={12}>
          <Card>
            <CardContent>
              <Typography variant="h6" gutterBottom>
                Available Privacy Controls
              </Typography>
              <Grid container spacing={2}>
                {controls.map((control) => (
                  <Grid item xs={12} md={6} key={control.id}>
                    <Card variant="outlined">
                      <CardContent>
                        <Box display="flex" justifyContent="space-between" alignItems="start" mb={2}>
                          <Typography variant="h6" component="div">
                            {control.name}
                          </Typography>
                          <Box display="flex" gap={1}>
                            <Chip
                              label={control.control_type}
                              size="small"
                              color={getControlTypeColor(control.control_type) as any}
                            />
                            <Chip
                              label={control.category.replace('_', ' ')}
                              size="small"
                              variant="outlined"
                            />
                          </Box>
                        </Box>
                        
                        <Typography variant="body2" color="text.secondary" sx={{ mb: 2 }}>
                          {control.description}
                        </Typography>

                        <Grid container spacing={1} mb={2}>
                          <Grid item xs={4}>
                            <Box textAlign="center">
                              <Typography variant="caption" color="text.secondary">
                                Effectiveness
                              </Typography>
                              <Typography variant="h6" color={getRatingColor(control.effectiveness_rating)}>
                                {control.effectiveness_rating}/5
                              </Typography>
                            </Box>
                          </Grid>
                          <Grid item xs={4}>
                            <Box textAlign="center">
                              <Typography variant="caption" color="text.secondary">
                                Cost
                              </Typography>
                              <Typography variant="h6" color={getRatingColor(6 - control.cost_rating)}>
                                {control.cost_rating}/5
                              </Typography>
                            </Box>
                          </Grid>
                          <Grid item xs={4}>
                            <Box textAlign="center">
                              <Typography variant="caption" color="text.secondary">
                                Complexity
                              </Typography>
                              <Typography variant="h6" color={getRatingColor(6 - control.complexity_rating)}>
                                {control.complexity_rating}/5
                              </Typography>
                            </Box>
                          </Grid>
                        </Grid>

                        <Box mb={1}>
                          <Typography variant="caption" color="text.secondary">
                            Effectiveness Rating
                          </Typography>
                          <LinearProgress
                            variant="determinate"
                            value={(control.effectiveness_rating / 5) * 100}
                            color="success"
                            sx={{ height: 6, borderRadius: 3 }}
                          />
                        </Box>
                      </CardContent>
                    </Card>
                  </Grid>
                ))}
              </Grid>
            </CardContent>
          </Card>
        </Grid>

        {/* Implementation Status */}
        <Grid item xs={12}>
          <Card>
            <CardContent>
              <Typography variant="h6" gutterBottom>
                Control Implementation Status
              </Typography>
              <TableContainer component={Paper} variant="outlined">
                <Table>
                  <TableHead>
                    <TableRow>
                      <TableCell>Vehicle</TableCell>
                      <TableCell>Control</TableCell>
                      <TableCell>Type</TableCell>
                      <TableCell>Status</TableCell>
                      <TableCell>Effectiveness</TableCell>
                      <TableCell>Implementation Date</TableCell>
                    </TableRow>
                  </TableHead>
                  <TableBody>
                    {implementations.map((implementation) => (
                      <TableRow key={implementation.id}>
                        <TableCell>{implementation.vehicle}</TableCell>
                        <TableCell>{implementation.control.name}</TableCell>
                        <TableCell>
                          <Chip
                            label={implementation.control.control_type}
                            size="small"
                            color={getControlTypeColor(implementation.control.control_type) as any}
                          />
                        </TableCell>
                        <TableCell>
                          <Chip
                            label={implementation.status.replace('_', ' ')}
                            color={getStatusColor(implementation.status) as any}
                            size="small"
                          />
                        </TableCell>
                        <TableCell>
                          <Box display="flex" alignItems="center" gap={1}>
                            <Typography variant="body2">
                              {implementation.effectiveness_achieved || 0}%
                            </Typography>
                            <LinearProgress
                              variant="determinate"
                              value={implementation.effectiveness_achieved || 0}
                              color="success"
                              sx={{ width: 60, height: 4, borderRadius: 2 }}
                            />
                          </Box>
                        </TableCell>
                        <TableCell>
                          {implementation.implementation_date 
                            ? new Date(implementation.implementation_date).toLocaleDateString()
                            : 'N/A'
                          }
                        </TableCell>
                      </TableRow>
                    ))}
                  </TableBody>
                </Table>
              </TableContainer>
            </CardContent>
          </Card>
        </Grid>
      </Grid>
    </Box>
  );
};

export default PrivacyControls;
