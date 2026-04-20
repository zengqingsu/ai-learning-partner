import React, useState, useEffect from 'react';
import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, Legend } from 'recharts';
import { BarChart, Bar } from 'recharts';
import { PieChart, Pie, Cell } from 'recharts';
import ApiService from '../services/api_optimized';

const MonitoringDashboard = () => {
  const [apiStats, setApiStats] = useState([]);
  const [systemStats, setSystemStats] = useState({});
  const [performanceSummary, setPerformanceSummary] = useState({});
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  const [liveData, setLiveData] = useState({});

  useEffect(() => {
    fetchPerformanceData();
    // 定时获取实时数据
    const interval = setInterval(() => {
      fetchLiveMonitoringData();
    }, 5000); // 每5秒更新一次

    return () => clearInterval(interval);
  }, []);

  const fetchPerformanceData = async () => {
    try {
      const apiService = new ApiService();
      const token = localStorage.getItem('token');
      
      if (!token) {
        setError('需要登录才能查看性能监控');
        return;
      }

      const response = await apiService.fetchWithTimeout('http://localhost:8000/api/monitoring', {
        method: 'GET',
        headers: {
          'Authorization': `Bearer ${token}`,
          'Content-Type': 'application/json'
        }
      });

      setApiStats(response.api_stats);
      setSystemStats(response.system_stats);
      setPerformanceSummary(response.performance_summary);
      setLoading(false);
    } catch (error) {
      console.error('获取性能数据失败:', error);
      setError('获取性能数据失败');
      setLoading(false);
    }
  };

  const fetchLiveMonitoringData = async () => {
    try {
      const apiService = new ApiService();
      const token = localStorage.getItem('token');
      
      if (!token) {
        return;
      }

      const response = await apiService.fetchWithTimeout('http://localhost:8000/api/monitoring/live', {
        method: 'GET',
        headers: {
          'Authorization': `Bearer ${token}`,
          'Content-Type': 'application/json'
        }
      });

      setLiveData(response.current_stats);
    } catch (error) {
      console.error('获取实时监控数据失败:', error);
    }
  };

  const formatResponseTimeData = () => {
    const data = [];
    
    if (apiStats && Object.keys(apiStats).length > 0) {
      Object.keys(apiStats).forEach(endpoint => {
        data.push({
          endpoint,
          avgTime: apiStats[endpoint].avg_time || 0,
          maxTime: apiStats[endpoint].max_time || 0,
          minTime: apiStats[endpoint].min_time || 0
        });
      });
    }
    
    return data;
  };

  const formatRequestCountData = () => {
    const data = [];
    
    if (apiStats && Object.keys(apiStats).length > 0) {
      Object.keys(apiStats).forEach(endpoint => {
        data.push({
          endpoint,
          count: apiStats[endpoint].count || 0,
          errors: apiStats[endpoint].errors || 0
        });
      });
    }
    
    return data;
  };

  const formatErrorDistributionData = () => {
    const data = [];
    
    if (performanceSummary.error_distribution) {
      Object.keys(performanceSummary.error_distribution).forEach(errorType => {
        data.push({
          type: errorType,
          value: performanceSummary.error_distribution[errorType]
        });
      });
    }
    
    return data;
  };

  const getErrorRate = (endpointStats) => {
    if (endpointStats && endpointStats.count > 0) {
      return (endpointStats.errors / endpointStats.count) * 100;
    }
    return 0;
  };

  const formatHours = (seconds) => {
    const hours = Math.floor(seconds / 3600);
    const minutes = Math.floor((seconds % 3600) / 60);
    return `${hours}小时${minutes}分钟`;
  };

  if (loading) {
    return <div className="flex justify-center items-center h-screen">
      <div className="text-center">
        <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-blue-500"></div>
        <p className="mt-4 text-gray-600">正在加载性能监控数据...</p>
      </div>
    </div>;
  }

  if (error) {
    return <div className="p-4 bg-red-100 border border-red-400 text-red-700 rounded">
      {error}
    </div>;
  }

  return (
    <div className="p-6">
      <h1 className="text-2xl font-bold mb-6 text-gray-800">AI Learning Partner - 性能监控</h1>
      
      {/* 实时监控卡片 */}
      <div className="grid grid-cols-1 md:grid-cols-4 gap-4 mb-8">
        <div className="bg-white shadow rounded-lg p-4">
          <h2 className="text-lg font-semibold text-gray-700 mb-2">系统运行时间</h2>
          <p className="text-xl font-bold text-blue-600">
            {formatHours(systemStats.uptime || 0)}
          </p>
          <p className="text-sm text-gray-500">从启动到现在</p>
        </div>
        
        <div className="bg-white shadow rounded-lg p-4">
          <h2 className="text-lg font-semibold text-gray-700 mb-2">总请求数</h2>
          <p className="text-xl font-bold text-green-600">
            {systemStats.total_requests || 0}
          </p>
          <p className="text-sm text-gray-500">所有API请求</p>
        </div>
        
        <div className="bg-white shadow rounded-lg p-4">
          <h2 className="text-lg font-semibold text-gray-700 mb-2">平均响应时间</h2>
          <p className="text-xl font-bold text-purple-600">
            {(systemStats.average_response_time || 0).toFixed(3)}s
          </p>
          <p className="text-sm text-gray-500">API平均响应时间</p>
        </div>
        
        <div className="bg-white shadow rounded-lg p-4">
          <h2 className="text-lg font-semibold text-gray-700 mb-2">峰值请求/分钟</h2>
          <p className="text-xl font-bold text-orange-600">
            {systemStats.peak_requests_per_minute || 0}
          </p>
          <p className="text-sm text-gray-500">每分钟最高请求数</p>
        </div>
      </div>
      
      {/* API响应时间图表 */}
      <div className="mb-8 bg-white shadow rounded-lg p-4">
        <h2 className="text-lg font-semibold text-gray-700 mb-4">API响应时间</h2>
        <div className="h-64">
          <LineChart
            width={800}
            height={300}
            data={formatResponseTimeData()}
            margin={{ top: 5, right: 30, left: 20, bottom: 5 }}
          >
            <CartesianGrid strokeDasharray="3 3" />
            <XAxis dataKey="endpoint" />
            <YAxis label={{ value: '响应时间(s)', angle: -90, position: 'insideLeft' }} />
            <Tooltip />
            <Legend />
            <Line type="monotone" dataKey="avgTime" stroke="#8884d8" name="平均时间" />
            <Line type="monotone" dataKey="maxTime" stroke="#82ca9d" name="最大时间" />
            <Line type="monotone" dataKey="minTime" stroke="#ffc658" name="最小时间" />
          </LineChart>
        </div>
      </div>
      
      {/* API请求量图表 */}
      <div className="mb-8 bg-white shadow rounded-lg p-4">
        <h2 className="text-lg font-semibold text-gray-700 mb-4">API请求量</2012>
        <div className="h-64">
          <BarChart
            width={800}
            height={300}
            data={formatRequestCountData()}
            margin={{ top: 5, right: 30, left: 20, bottom: 5 }}
          >
            <CartesianGrid strokeDasharray="3 3" />
            <XAxis dataKey="endpoint" />
            <YAxis />
            <Tooltip />
            <Legend />
            <Bar dataKey="count" fill="#8884d8" name="请求数" />
            <Bar dataKey="errors" fill="#ffc658" name="错误数" />
          </BarChart>
        </div>
      </div>
      
      {/* 错误分布 */}
      <div className="mb-8 bg-white shadow rounded-lg p-4">
        <h2 className="text-lg font-semibold text-gray-700 mb-4">错误类型分布</h2>
        <div className="h-64">
          <PieChart width={800} height={300}>
            <Pie
              data={formatErrorDistributionData()}
              cx={400}
              cy={150}
              labelLine={true}
              label={({ type, value }) => `${type}: ${value}`}
              outerRadius={80}
              fill="#8884d8"
              dataKey="value"
            >
              {formatErrorDistributionData().map((entry, index) => (
                <Cell key={`cell-${index}`} fill={`hsl(${index * 60}, 70%, 50%)`} />
              ))}
            </Pie>
            <Tooltip />
          </PieChart>
        </div>
      </div>
      
      {/* API统计表格 */}
      <div className="mb-8 bg-white shadow rounded-lg p-4">
        <h2 className="text-lg font-semibold text-gray-700 mb-4">API详细统计</h2>
        <table className="min-w-full divide-y divide-gray-200">
          <thead className="bg-gray-50">
            <tr>
              <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">API端点</th>
              <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">请求数</th>
              <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">平均时间</th>
              <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">最大时间</th>
              <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">最小时间</th>
              <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">错误数</th>
              <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">错误率</th>
            </tr>
          </thead>
          <tbody className="bg-white divide-y divide-gray-200">
            {formatResponseTimeData().map((item, index) => (
              <tr key={index}>
                <td className="px-6 py-4 whitespace-nowrap text-sm font-medium text-gray-900">{item.endpoint}</td>
                <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-500">{item.count}</td>
                <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-500">{item.avgTime.toFixed(3)}s</td>
                <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-500">{item.maxTime.toFixed(3)}s</td>
                <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-500">{item.minTime.toFixed(3)}s</td>
                <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-500">{item.errors}</td>
                <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-500">
                  {getErrorRate(item).toFixed(2)}%
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
      
      {/* 实时数据 */}
      <div className="mb-8 bg-white shadow rounded-lg p-4">
        <h2 className="text-lg font-semibold text-gray-700 mb-4">实时监控数据</h2>
        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
          <div className="bg-blue-50 p-4 rounded">
            <h3 className="text-md font-semibold text-blue-700 mb-2">最活跃API</h3>
            <p className="text-lg font-bold">{liveData.most_active_endpoint || '无数据'}</p>
          </div>
          <div className="bg-red-50 p-4 rounded">
            <h3 className="text-md font-semibold text-red-700 mb-2">最高错误率API</h3>
            <p className="text-lg font-bold">{liveData.highest_error_rate || '无数据'}</p>
          </div>
        </div>
      </div>
      
      {/* 监控信息 */}
      <div className="bg-gray-50 p-4 rounded-lg">
        <h3 className="text-md font-semibold text-gray-700 mb-2">监控说明</h3>
        <p className="text-sm text-gray-600">
          性能监控系统实时跟踪API性能指标，包括：
        </p>
        <ul className="list-disc pl-5 text-sm text-gray-600 mt-2">
          <li>API响应时间（平均、最大、最小）</li>
          <li>请求量和错误率</li>
          <li>错误类型分布</li>
          <li>系统运行时间</li>
          <li>用户活跃度统计</li>
          <li>峰值请求频率</li>
        </ul>
      </div>
    </div>
  );
};

export default MonitoringDashboard;