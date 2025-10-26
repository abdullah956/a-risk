import React from 'react';
import {
  LineChart,
  Line,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  ResponsiveContainer,
  Legend,
} from 'recharts';

interface RiskTrendChartProps {
  data: any[];
}

const RiskTrendChart: React.FC<RiskTrendChartProps> = ({ data }) => {
  // Mock data for demonstration
  const mockData = [
    { date: '2024-01-01', riskScore: 65, vehicleCount: 5 },
    { date: '2024-01-02', riskScore: 68, vehicleCount: 5 },
    { date: '2024-01-03', riskScore: 62, vehicleCount: 5 },
    { date: '2024-01-04', riskScore: 70, vehicleCount: 5 },
    { date: '2024-01-05', riskScore: 58, vehicleCount: 5 },
    { date: '2024-01-06', riskScore: 55, vehicleCount: 5 },
    { date: '2024-01-07', riskScore: 52, vehicleCount: 5 },
  ];

  const chartData = data.length > 0 ? data : mockData;

  return (
    <ResponsiveContainer width="100%" height={300}>
      <LineChart data={chartData}>
        <CartesianGrid strokeDasharray="3 3" />
        <XAxis 
          dataKey="date" 
          tick={{ fontSize: 12 }}
          tickFormatter={(value) => new Date(value).toLocaleDateString()}
        />
        <YAxis 
          domain={[0, 100]}
          tick={{ fontSize: 12 }}
        />
        <Tooltip 
          labelFormatter={(value) => new Date(value).toLocaleDateString()}
          formatter={(value: any, name: string) => [
            `${value.toFixed(1)}${name === 'riskScore' ? '%' : ''}`,
            name === 'riskScore' ? 'Risk Score' : 'Vehicle Count'
          ]}
        />
        <Legend />
        <Line
          type="monotone"
          dataKey="riskScore"
          stroke="#ef4444"
          strokeWidth={3}
          dot={{ fill: '#ef4444', strokeWidth: 2, r: 4 }}
          activeDot={{ r: 6 }}
        />
      </LineChart>
    </ResponsiveContainer>
  );
};

export default RiskTrendChart;
