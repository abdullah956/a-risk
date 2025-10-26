import React, { useState, useEffect } from 'react';
import {
  Box,
  Typography,
  Card,
  CardContent,
  Grid,
  Chip,
  Button,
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

interface MitigationStrategy {
  id: string;
  name: string;
  strategy_type: string;
  description: string;
  effectiveness_score: number;
  cost_level: string;
  implementation_complexity: string;
}

interface MitigationImplementation {
  id: string;
  vehicle: string;
  strategy: MitigationStrategy;
  status: string;
  effectiveness_achieved: number;
  implementation_date: string;
}

const MitigationStrategies: React.FC = () => {
  const [strategies, setStrategies] = useState<MitigationStrategy[]>([]);
  const [implementations, setImplementations] = useState<MitigationImplementation[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchData();
  }, []);

  const fetchData = async () => {
    try {
      setLoading(true);
      const [strategiesData, implementationsData] = await Promise.all([
        apiService.getMitigationStrategies(),
        apiService.getMitigationImplementations(),
      ]);
      setStrategies(strategiesData.results || strategiesData);
      setImplementations(implementationsData.results || implementationsData);
    } catch (error) {
      console.error('Error fetching data:', error);
    } finally {
      setLoading(false);
    }
  };

  const getCostColor = (level: string) => {
    switch (level) {
      case 'low': return 'success';
      case 'medium': return 'warning';
      case 'high': return 'error';
      default: return 'default';
    }
  };

  const getComplexityColor = (level: string) => {
    switch (level) {
      case 'low': return 'success';
      case 'medium': return 'warning';
      case 'high': return 'error';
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

  return (
    <Box>
      <Typography variant="h4" gutterBottom>
        Mitigation Strategies
      </Typography>
      <Typography variant="body1" color="text.secondary" sx={{ mb: 3 }}>
        Manage privacy risk mitigation strategies and their implementations
      </Typography>

      <Grid container spacing={3}>
        {/* Summary Cards */}
        <Grid item xs={12} md={3}>
          <Card>
            <CardContent>
              <Typography color="text.secondary" gutterBottom>
                Total Strategies
              </Typography>
              <Typography variant="h4">
                {strategies.length}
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

        {/* Mitigation Strategies */}
        <Grid item xs={12}>
          <Card>
            <CardContent>
              <Typography variant="h6" gutterBottom>
                Available Mitigation Strategies
              </Typography>
              <Grid container spacing={2}>
                {strategies.map((strategy) => (
                  <Grid item xs={12} md={6} key={strategy.id}>
                    <Card variant="outlined">
                      <CardContent>
                        <Box display="flex" justifyContent="space-between" alignItems="start" mb={2}>
                          <Typography variant="h6" component="div">
                            {strategy.name}
                          </Typography>
                          <Chip
                            label={strategy.strategy_type.replace('_', ' ')}
                            size="small"
                            color="primary"
                          />
                        </Box>
                        
                        <Typography variant="body2" color="text.secondary" sx={{ mb: 2 }}>
                          {strategy.description}
                        </Typography>

                        <Box display="flex" gap={1} mb={2}>
                          <Chip
                            label={`${strategy.effectiveness_score}% effective`}
                            size="small"
                            color="success"
                          />
                          <Chip
                            label={`${strategy.cost_level} cost`}
                            size="small"
                            color={getCostColor(strategy.cost_level) as any}
                          />
                          <Chip
                            label={`${strategy.implementation_complexity} complexity`}
                            size="small"
                            color={getComplexityColor(strategy.implementation_complexity) as any}
                          />
                        </Box>

                        <Box mb={1}>
                          <Typography variant="caption" color="text.secondary">
                            Effectiveness
                          </Typography>
                          <LinearProgress
                            variant="determinate"
                            value={strategy.effectiveness_score}
                            color="success"
                            sx={{ height: 6, borderRadius: 3 }}
                          />
                        </Box>

                        <Button size="small" variant="outlined" fullWidth>
                          Implement Strategy
                        </Button>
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
                Implementation Status
              </Typography>
              <TableContainer component={Paper} variant="outlined">
                <Table>
                  <TableHead>
                    <TableRow>
                      <TableCell>Vehicle</TableCell>
                      <TableCell>Strategy</TableCell>
                      <TableCell>Status</TableCell>
                      <TableCell>Effectiveness</TableCell>
                      <TableCell>Implementation Date</TableCell>
                    </TableRow>
                  </TableHead>
                  <TableBody>
                    {implementations.map((implementation) => (
                      <TableRow key={implementation.id}>
                        <TableCell>{implementation.vehicle}</TableCell>
                        <TableCell>{implementation.strategy.name}</TableCell>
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

export default MitigationStrategies;
