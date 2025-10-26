import React, { useState, useEffect } from 'react';
import {
  Box,
  Typography,
  Card,
  CardContent,
  Grid,
  Button,
  Table,
  TableBody,
  TableCell,
  TableContainer,
  TableHead,
  TableRow,
  Paper,
  Chip,
  Dialog,
  DialogTitle,
  DialogContent,
  DialogActions,
  FormControl,
  InputLabel,
  Select,
  MenuItem,
  TextField,
} from '@mui/material';
import {
  Download as DownloadIcon,
  Add as AddIcon,
  Visibility as ViewIcon,
} from '@mui/icons-material';
import { apiService } from '../services/apiService';

interface ReportTemplate {
  id: string;
  name: string;
  report_type: string;
  description: string;
  is_active: boolean;
}

interface GeneratedReport {
  id: string;
  title: string;
  template: ReportTemplate;
  vehicle: string;
  status: string;
  generated_at: string;
  download_count: number;
}

const Reports: React.FC = () => {
  const [templates, setTemplates] = useState<ReportTemplate[]>([]);
  const [reports, setReports] = useState<GeneratedReport[]>([]);
  const [loading, setLoading] = useState(true);
  const [openDialog, setOpenDialog] = useState(false);
  const [selectedTemplate, setSelectedTemplate] = useState('');
  const [selectedVehicle, setSelectedVehicle] = useState('');
  const [reportTitle, setReportTitle] = useState('');

  useEffect(() => {
    fetchData();
  }, []);

  const fetchData = async () => {
    try {
      setLoading(true);
      const [templatesData, reportsData] = await Promise.all([
        apiService.getReportTemplates(),
        apiService.getGeneratedReports(),
      ]);
      setTemplates(templatesData.results || templatesData);
      setReports(reportsData.results || reportsData);
    } catch (error) {
      console.error('Error fetching data:', error);
    } finally {
      setLoading(false);
    }
  };

  const handleGenerateReport = () => {
    setOpenDialog(true);
  };

  const handleCloseDialog = () => {
    setOpenDialog(false);
    setSelectedTemplate('');
    setSelectedVehicle('');
    setReportTitle('');
  };

  const handleSubmitReport = async () => {
    if (!selectedTemplate || !selectedVehicle || !reportTitle) return;
    
    try {
      // Generate new report
      const newReport = {
        template: selectedTemplate,
        vehicle: selectedVehicle,
        title: reportTitle,
        parameters: {
          date_range: '30d',
          include_charts: true,
        },
      };
      
      // In a real app, you would call the API here
      console.log('Generating report:', newReport);
      
      handleCloseDialog();
      fetchData(); // Refresh data
    } catch (error) {
      console.error('Error generating report:', error);
    }
  };

  const getStatusColor = (status: string) => {
    switch (status) {
      case 'completed': return 'success';
      case 'generating': return 'warning';
      case 'failed': return 'error';
      default: return 'default';
    }
  };

  const getReportTypeColor = (type: string) => {
    switch (type) {
      case 'risk_assessment': return 'error';
      case 'compliance_report': return 'success';
      case 'mitigation_status': return 'warning';
      case 'privacy_audit': return 'info';
      default: return 'default';
    }
  };

  return (
    <Box>
      <Box display="flex" justifyContent="space-between" alignItems="center" mb={3}>
        <Typography variant="h4" gutterBottom>
          Reports
        </Typography>
        <Button
          variant="contained"
          startIcon={<AddIcon />}
          onClick={handleGenerateReport}
        >
          Generate Report
        </Button>
      </Box>

      <Grid container spacing={3}>
        {/* Summary Cards */}
        <Grid item xs={12} md={3}>
          <Card>
            <CardContent>
              <Typography color="text.secondary" gutterBottom>
                Report Templates
              </Typography>
              <Typography variant="h4">
                {templates.length}
              </Typography>
            </CardContent>
          </Card>
        </Grid>

        <Grid item xs={12} md={3}>
          <Card>
            <CardContent>
              <Typography color="text.secondary" gutterBottom>
                Generated Reports
              </Typography>
              <Typography variant="h4">
                {reports.length}
              </Typography>
            </CardContent>
          </Card>
        </Grid>

        <Grid item xs={12} md={3}>
          <Card>
            <CardContent>
              <Typography color="text.secondary" gutterBottom>
                Completed
              </Typography>
              <Typography variant="h4" color="success.main">
                {reports.filter(r => r.status === 'completed').length}
              </Typography>
            </CardContent>
          </Card>
        </Grid>

        <Grid item xs={12} md={3}>
          <Card>
            <CardContent>
              <Typography color="text.secondary" gutterBottom>
                Total Downloads
              </Typography>
              <Typography variant="h4">
                {reports.reduce((sum, r) => sum + r.download_count, 0)}
              </Typography>
            </CardContent>
          </Card>
        </Grid>

        {/* Report Templates */}
        <Grid item xs={12}>
          <Card>
            <CardContent>
              <Typography variant="h6" gutterBottom>
                Available Report Templates
              </Typography>
              <Grid container spacing={2}>
                {templates.map((template) => (
                  <Grid item xs={12} md={6} key={template.id}>
                    <Card variant="outlined">
                      <CardContent>
                        <Box display="flex" justifyContent="space-between" alignItems="start" mb={2}>
                          <Typography variant="h6" component="div">
                            {template.name}
                          </Typography>
                          <Chip
                            label={template.report_type.replace('_', ' ')}
                            color={getReportTypeColor(template.report_type) as any}
                            size="small"
                          />
                        </Box>
                        
                        <Typography variant="body2" color="text.secondary" sx={{ mb: 2 }}>
                          {template.description}
                        </Typography>

                        <Box display="flex" gap={1}>
                          <Chip
                            label={template.is_active ? 'Active' : 'Inactive'}
                            color={template.is_active ? 'success' : 'default'}
                            size="small"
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

        {/* Generated Reports */}
        <Grid item xs={12}>
          <Card>
            <CardContent>
              <Typography variant="h6" gutterBottom>
                Generated Reports
              </Typography>
              <TableContainer component={Paper} variant="outlined">
                <Table>
                  <TableHead>
                    <TableRow>
                      <TableCell>Title</TableCell>
                      <TableCell>Template</TableCell>
                      <TableCell>Vehicle</TableCell>
                      <TableCell>Status</TableCell>
                      <TableCell>Generated</TableCell>
                      <TableCell>Downloads</TableCell>
                      <TableCell>Actions</TableCell>
                    </TableRow>
                  </TableHead>
                  <TableBody>
                    {reports.map((report) => (
                      <TableRow key={report.id}>
                        <TableCell>{report.title}</TableCell>
                        <TableCell>
                          <Chip
                            label={report.template.name}
                            size="small"
                            color={getReportTypeColor(report.template.report_type) as any}
                          />
                        </TableCell>
                        <TableCell>{report.vehicle}</TableCell>
                        <TableCell>
                          <Chip
                            label={report.status}
                            color={getStatusColor(report.status) as any}
                            size="small"
                          />
                        </TableCell>
                        <TableCell>
                          {new Date(report.generated_at).toLocaleDateString()}
                        </TableCell>
                        <TableCell>{report.download_count}</TableCell>
                        <TableCell>
                          <Box display="flex" gap={1}>
                            <Button size="small" startIcon={<ViewIcon />}>
                              View
                            </Button>
                            <Button 
                              size="small" 
                              startIcon={<DownloadIcon />}
                              disabled={report.status !== 'completed'}
                            >
                              Download
                            </Button>
                          </Box>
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

      {/* Generate Report Dialog */}
      <Dialog open={openDialog} onClose={handleCloseDialog} maxWidth="sm" fullWidth>
        <DialogTitle>Generate New Report</DialogTitle>
        <DialogContent>
          <TextField
            fullWidth
            label="Report Title"
            value={reportTitle}
            onChange={(e) => setReportTitle(e.target.value)}
            margin="normal"
          />
          
          <FormControl fullWidth margin="normal">
            <InputLabel>Select Template</InputLabel>
            <Select
              value={selectedTemplate}
              onChange={(e) => setSelectedTemplate(e.target.value)}
            >
              {templates.map((template) => (
                <MenuItem key={template.id} value={template.id}>
                  {template.name}
                </MenuItem>
              ))}
            </Select>
          </FormControl>

          <FormControl fullWidth margin="normal">
            <InputLabel>Select Vehicle</InputLabel>
            <Select
              value={selectedVehicle}
              onChange={(e) => setSelectedVehicle(e.target.value)}
            >
              <MenuItem value="all">All Vehicles</MenuItem>
              <MenuItem value="AV001">AV001 - Tesla Model S</MenuItem>
              <MenuItem value="AV002">AV002 - Waymo Pacifica</MenuItem>
              <MenuItem value="AV003">AV003 - Cruise Bolt</MenuItem>
            </Select>
          </FormControl>
        </DialogContent>
        <DialogActions>
          <Button onClick={handleCloseDialog}>Cancel</Button>
          <Button onClick={handleSubmitReport} variant="contained">
            Generate Report
          </Button>
        </DialogActions>
      </Dialog>
    </Box>
  );
};

export default Reports;
