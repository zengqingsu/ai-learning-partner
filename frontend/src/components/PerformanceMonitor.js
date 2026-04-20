// 性能监控组件 - 简化版本
import React, { useState, useEffect } from 'react';

const PerformanceMonitor = () => {
  const [monitoringData, setMonitoringData] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    fetchMonitoringData();
  }, []);

  const fetchMonitoringData = async () => {
    try {
      const response = await fetch('/api/monitoring', {
        method: 'GET',
        headers: {
          'Content-Type': 'application/json'
        }
      });
      
      if (!response.ok) {
        throw new Error('API请求失败');
      }
      
      const data = await response.json();
      setMonitoringData(data);
      setLoading(false);
    } catch (err) {
      setError(err.message);
      setLoading(false);
    }
  };

  const formatResponseTime = (seconds) => {
    return seconds.toFixed(3) + 's';
  };

  const calculateErrorRate = (errors, requests) => {
    if (requests === 0) return 0;
    return (errors / requests) * 100;
  };

  if (loading) {
    return (
      <div className="text-center">
        <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-blue-500"></div>
        <p className="mt-4 text-gray-600">正在加载性能数据...</p>
      </div>
    );
  }

  if (error) {
    return (
      <div className="p-4 bg-red-100 border border-red-400 text-red-700 rounded">
        错误：{error}
      </div>
    );
  }

  if (!monitoringData) {
    return (
      <div className="text-center">
        <p className="text-gray-600">暂无性能数据</p>
      </div>
    );
  }

  return (
    <div className="p-6 bg-gray-50 rounded-lg">
      <h2 className="text-xl font-bold mb-4 text-gray-800">性能监控</h2>
      
      {/* 系统概览 */}
      <div className="grid grid-cols-1 md:grid-cols-3 gap-4 mb-6">
        <div className="bg-white shadow rounded-lg p-4">
          <h3 className="text-lg font-semibold text-gray-700 mb-2">系统运行时间</h3>
          <p className="text-xl font-bold text-blue-600">
            {formatResponseTime(monitoringData.system_stats?.uptime || 0)}
          </p>
          <p className="text-sm text-gray-500">系统启动时间</p>
        </div>
        
        <div className="bg-white shadow rounded-lg p-4">
          <h3 className="text-lg font-semibold text-gray-700 mb-2">总请求数</h3>
          <p className="text-xl font-bold text-green-600">
            {monitoringData.system_stats?.total_requests || 0}
          </p>
          <p className="text-sm text-gray-500">所有API请求总数</p>
        </div>
        
        <div className="bg-white shadow rounded-lg p-4">
          <h3 className="text-lg font-semibold text-gray-700 mb-2">平均响应时间</h3>
          <p className="text-xl font-bold text-purple-600">
            {formatResponseTime(monitoringData.system_stats?.average_response_time || 0)}
          </p>
          <p className="text-sm text-gray-500">API平均响应时间</p>
        </div>
      </div>

      {/* API性能 */}
      <div className="mb-6 bg-white shadow rounded-lg p-4">
        <h3 className="text-lg font-semibold text-gray-700 mb-4">API性能指标</h3>
        <div className="overflow-x-auto">
          <table className="min-w-full divide-y divide-gray-200">
            <thead className="bg-gray-50">
              <tr>
                <th className="px-4 py-2 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">API端点</th>
                <th className="px-4 py-2 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">请求数</th>
                <th className="px-4 py-2 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">平均时间</th>
                <th className="px-4 py-2 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">最大时间</th>
                <th className="px-4 py-2 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">最小时间</th>
                <th className="px-4 py-2 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">错误数</th>
                <th className="px-4 py-2 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">错误率</th>
              </tr>
            </thead>
            <tbody className="bg-white divide-y divide-gray-200">
              {Object.keys(monitoringData.api_stats || {}).map(endpoint => {
                const stats = monitoringData.api_stats[endpoint];
                const errorRate = calculateErrorRate(stats.errors || 0, stats.count || 0);
                
                return (
                  <tr key={endpoint}>
                    <td className="px-4 py-2 whitespace-nowrap text-sm font-medium text-gray-900">{endpoint}</td>
                    <td className="px-4 py-2 whitespace-nowrap text-sm text-gray-500">{stats.count || 0}</td>
                    <td className="px-4 py-2 whitespace-nowrap text-sm text-gray-500">{formatResponseTime(stats.avg_time || 0)}</td>
                    <td className="px-4 py-2 whitespace-nowrap text-sm text-gray-500">{formatResponseTime(stats.max_time || 0)}</td>
                    <td className="px-4 py-2 whitespace-nowrap text-sm text-gray-500">{formatResponseTime(stats.min_time || 0)}</td>
                    <td className="px-4 py-2 whitespace-nowrap text-sm text-gray-500">{stats.errors || 0}</td>
                    <td className="px-4 py-2 whitespace-nowrap text-sm text-gray-500">{errorRate.toFixed(2)}%</td>
                  </tr>
                );
              })}
            </tbody>
          </table>
        </div>
      </div>

      {/* 错误分布 */}
      <div className="mb-6 bg-white shadow rounded-lg p-4">
        <h3 className="text-lg font-semibold text-gray-700 mb-4">错误分布</h3>
        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
          <div>
            <h4 className="font-medium text-gray-600 mb-2">错误类型</h4>
            <ul className="space-y-2">
              {Object.keys(monitoringData.perf_data?.error_counts || {}).map(errorType => (
                <li key={errorType} className="flex items-center">
                  <span className="text-sm text-gray-500">{errorType}</span>
                  <span className="ml-2 text-sm font-medium text-red-600">
                    {monitoringData.perf_data.error_counts[errorType]}
                  </span>
                </li>
              ))}
            </ul>
          </div>
          <div>
            <h4 className="font-medium text-gray-600 mb-2">每小时请求</h4>
            <ul className="space-y-2">
              {Object.keys(monitoringData.perf_data?.hourly_requests || {}).map(hour => (
                <li key={hour} className="flex items-center">
                  <span className="text-sm text-gray-500">{hour}</span>
                  <span className="ml-2 text-sm font-medium text-blue-600">
                    {monitoringData.perf_data.hourly_requests[hour]}
                  </span>
                </li>
              ))}
            </ul>
          </div>
        </div>
      </div>

      {/* 用户活跃度 */}
      <div className="bg-white shadow rounded-lg p-4">
        <h3 className="text-lg font-semibold text-gray-700 mb-4">用户活跃度</h3>
        <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
          <div>
            <h4 className="font-medium text-gray-600 mb-2">活跃用户</h4>
            <p className="text-xl font-bold text-green-600">{Object.keys(monitoringData.user_stats || {}).length}</p>
          </div>
          <div>
            <h4 className="font-medium text-gray-600 mb-2">总请求数</h4>
            <p className="text-xl font-bold text-blue-600">{monitoringData.system_stats?.total_requests || 0}</p>
          </div>
          <div>
            <h4 className="font-medium text-gray-600 mb-2">峰值请求</h4>
            <p className="text-xl font-bold text-orange-600">{monitoringData.system_stats?.peak_requests_per_minute || 0}</p>
            <p className="text-sm text-gray-500">每分钟最大请求数</p>
          </div>
        </div>
      </div>
    </div>
  );
};

export default PerformanceMonitor;