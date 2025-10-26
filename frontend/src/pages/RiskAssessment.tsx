import React, { useState, useEffect } from 'react';
import {
  Box,
  Typography,
  Card,
  CardContent,
  Grid,
  Table,
  TableBody,
  TableCell,
  TableContainer,
  TableHead,
  TableRow,
  Paper,
  Chip,
  Button,
  Dialog,
  DialogTitle,
  DialogContent,
  DialogActions,
  TextField,
  FormControl,
  InputLabel,
  Select,
  MenuItem,
} from '@mui/material';
import { Add as AddIcon } from '@mui/icons-material';
import { apiService } from '../services/apiService';

interface Vehicle {
  id: string;
  vehicle_id: string;
  make: string;
  model: string;
  year: number;
  vehicle_type: string;
}

interface RiskAssessment {
  id: string;
  vehicle: Vehicle;
  overall_risk_score: number;
  status: string;
  assessment_date: string;
  assessor: string;
}

const RiskAssessment: React.FC = () => {
  const [vehicles, setVehicles] = useState<Vehicle[]>([]);
  const [assessments, setAssessments] = useState<RiskAssessment[]>([]);
  const [loading, setLoading] = useState(true);
  const [openDialog, setOpenDialog] = useState(false);
  const [selectedVehicle, setSelectedVehicle] = useState('');

  useEffect(() => {
    fetchData();
  }, []);

  const fetchData = async () => {
    try {
      setLoading(true);
      const [vehiclesData, assessmentsData] = await Promise.all([
        apiService.getVehicles(),
        apiService.getRiskAssessments(),
      ]);
      setVehicles(vehiclesData.results || vehiclesData);
      setAssessments(assessmentsData.results || assessmentsData);
    } catch (error) {
      console.error('Error fetching data:', error);
    } finally {
      setLoading(false);
    }
  };

  const handleCreateAssessment = () => {
    setOpenDialog(true);
  };

  const handleCloseDialog = () => {
    setOpenDialog(false);
    setSelectedVehicle('');
  };

  const handleSubmitAssessment = async () => {
    if (!selectedVehicle) return;
    
    try {
      // Create new assessment
      const newAssessment = {
        vehicle: selectedVehicle,
        overall_risk_score: Math.floor(Math.random() * 40) + 30, // Mock score
        notes: 'New risk assessment created',
      };
      
      // In a real app, you would call the API here
      console.log('Creating assessment:', newAssessment);
      
      handleCloseDialog();
      fetchData(); // Refresh data
    } catch (error) {
      console.error('Error creating assessment:', error);
    }
  };

  const getRiskColor = (score: number) => {
    if (score >= 80) return 'error';
    if (score >= 60) return 'warning';
    if (score >= 40) return 'info';
    return 'success';
  };

  const getRiskLabel = (score: number) => {
    if (score >= 80) return 'Critical';
    if (score >= 60) return 'High';
    if (score >= 40) return 'Medium';
    return 'Low';
  };

  return (
    <Box>
      <Box display="flex" justifyContent="space-between" alignItems="center" mb={3}>
        <Typography variant="h4" gutterBottom>
          Risk Assessment
        </Typography>
        <Button
          variant="contained"
          startIcon={<AddIcon />}
          onClick={handleCreateAssessment}
        >
          New Assessment
        </Button>
      </Box>

      <Grid container spacing={3}>
        {/* Summary Cards */}
        <Grid item xs={12} md={3}>
          <Card>
            <CardContent>
              <Typography color="text.secondary" gutterBottom>
                Total Vehicles
              </Typography>
              <Typography variant="h4">
                {vehicles.length}
              </Typography>
            </CardContent>
          </Card>
        </Grid>

        <Grid item xs={12} md={3}>
          <Card>
            <CardContent>
              <Typography color="text.secondary" gutterBottom>
                Assessments
              </Typography>
              <Typography variant="h4">
                {assessments.length}
              </Typography>
            </CardContent>
          </Card>
        </Grid>

        <Grid item xs={12} md={3}>
          <Card>
            <CardContent>
              <Typography color="text.secondary" gutterBottom>
                High Risk
              </Typography>
              <Typography variant="h4" color="error">
                {assessments.filter(a => a.overall_risk_score >= 70).length}
              </Typography>
            </CardContent>
          </Card>
        </Grid>

        <Grid item xs={12} md={3}>
          <Card>
            <CardContent>
              <Typography color="text.secondary" gutterBottom>
                Avg Risk Score
              </Typography>
              <Typography variant="h4">
                {assessments.length > 0 
                  ? (assessments.reduce((sum, a) => sum + a.overall_risk_score, 0) / assessments.length).toFixed(1)
                  : '0'
                }
              </Typography>
            </CardContent>
          </Card>
        </Grid>

        {/* Risk Assessments Table */}
        <Grid item xs={12}>
          <Card>
            <CardContent>
              <Typography variant="h6" gutterBottom>
                Recent Risk Assessments
              </Typography>
              <TableContainer component={Paper} variant="outlined">
                <Table>
                  <TableHead>
                    <TableRow>
                      <TableCell>Vehicle</TableCell>
                      <TableCell>Risk Score</TableCell>
                      <TableCell>Status</TableCell>
                      <TableCell>Assessor</TableCell>
                      <TableCell>Date</TableCell>
                      <TableCell>Actions</TableCell>
                    </TableRow>
                  </TableHead>
                  <TableBody>
                    {assessments.map((assessment) => (
                      <TableRow key={assessment.id}>
                        <TableCell>
                          {assessment.vehicle.vehicle_id} - {assessment.vehicle.make} {assessment.vehicle.model}
                        </TableCell>
                        <TableCell>
                          <Chip
                            label={`${assessment.overall_risk_score}% - ${getRiskLabel(assessment.overall_risk_score)}`}
                            color={getRiskColor(assessment.overall_risk_score) as any}
                            size="small"
                          />
                        </TableCell>
                        <TableCell>
                          <Chip
                            label={assessment.status}
                            color={assessment.status === 'completed' ? 'success' : 'warning'}
                            size="small"
                          />
                        </TableCell>
                        <TableCell>{assessment.assessor}</TableCell>
                        <TableCell>
                          {new Date(assessment.assessment_date).toLocaleDateString()}
                        </TableCell>
                        <TableCell>
                          <Button size="small" variant="outlined">
                            View Details
                          </Button>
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

      {/* Create Assessment Dialog */}
      <Dialog open={openDialog} onClose={handleCloseDialog} maxWidth="sm" fullWidth>
        <DialogTitle>Create New Risk Assessment</DialogTitle>
        <DialogContent>
          <FormControl fullWidth margin="normal">
            <InputLabel>Select Vehicle</InputLabel>
            <Select
              value={selectedVehicle}
              onChange={(e) => setSelectedVehicle(e.target.value)}
            >
              {vehicles.map((vehicle) => (
                <MenuItem key={vehicle.id} value={vehicle.id}>
                  {vehicle.vehicle_id} - {vehicle.make} {vehicle.model}
                </MenuItem>
              ))}
            </Select>
          </FormControl>
        </DialogContent>
        <DialogActions>
          <Button onClick={handleCloseDialog}>Cancel</Button>
          <Button onClick={handleSubmitAssessment} variant="contained">
            Create Assessment
          </Button>
        </DialogActions>
      </Dialog>
    </Box>
  );
};

export default RiskAssessment;
