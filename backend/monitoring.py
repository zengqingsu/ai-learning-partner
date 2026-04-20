"""
性能监控模块 - 实时跟踪API性能指标
"""

import time
import logging
from datetime import datetime
from collections import defaultdict
import json

# 性能监控日志
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

class PerformanceMonitor:
    def __init__(self):
        self.api_stats = defaultdict(lambda: {
            'count': 0,
            'total_time': 0,
            'errors': 0,
            'avg_time': 0,
            'max_time': 0,
            'min_time': 999999
        })
        self.user_stats = defaultdict(lambda: {
            'requests': 0,
            'last_active': None,
            'avg_response_time': 0
        })
        self.system_stats = {
            'total_requests': 0,
            'average_response_time': 0,
            'uptime': datetime.now(),
            'peak_requests_per_minute': 0
        }
        
        # 性能数据存储
        self.perf_data = {
            'response_times': [],
            'error_counts': defaultdict(lambda: 0),
            'hourly_requests': defaultdict(lambda: 0)
        }
        
        # 设置监控数据路径
        self.perf_file_path = "performance_data.json"
    
    def record_request(self, endpoint, start_time, end_time, user_id=None):
        """记录API请求"""
        elapsed = end_time - start_time
        
        # 更新API统计
        self.api_stats[endpoint]['count'] += 1
        self.api_stats[endpoint]['total_time'] += elapsed
        self.api_stats[endpoint]['avg_time'] = self.api_stats[endpoint]['total_time'] / self.api_stats[endpoint]['count']
        
        # 更新最大最小时间
        if elapsed > self.api_stats[endpoint]['max_time']:
            self.api_stats[endpoint]['max_time'] = elapsed
        if elapsed < self.api_stats[endpoint]['min_time']:
            self.api_stats[endpoint]['min_time'] = elapsed
        
        # 更新用户统计
        if user_id:
            self.user_stats[user_id]['requests'] += 1
            self.user_stats[user_id]['last_active'] = datetime.now()
            self.user_stats[user_id]['avg_response_time'] = (
                (self.user_stats[user_id]['requests'] - 1) * self.user_stats[user_id]['avg_response_time'] + elapsed
            ) / self.user_stats[user_id]['requests']
        
        # 更新系统统计
        self.system_stats['total_requests'] += 1
        self.perf_data['response_times'].append(elapsed)
        
        # 每小时请求统计
        hour_key = datetime.now().strftime('%Y-%m-%d %H')
        self.perf_data['hourly_requests'][hour_key] += 1
        
        # 计算峰值请求速率
        current_minute = datetime.now().strftime('%Y-%m-%d %H:%M')
        if self.perf_data['hourly_requests'][hour_key] > self.system_stats['peak_requests_per_minute']:
            self.system_stats['peak_requests_per_minute'] = self.perf_data['hourly_requests'][hour_key]
        
        # 保存到文件
        self.save_performance_data()
        
        logger.info(f"API请求记录: {endpoint}, 时间: {elapsed:.3f}s")
    
    def record_error(self, endpoint, error_type, user_id=None):
        """记录错误"""
        self.api_stats[endpoint]['errors'] += 1
        self.perf_data['error_counts'][error_type] += 1
        
        logger.error(f"API错误记录: {endpoint}, 类型: {error_type}, 用户: {user_id}")
        
        # 保存到文件
        self.save_performance_data()
    
    def save_performance_data(self):
        """保存性能数据到文件"""
        try:
            data = {
                'api_stats': dict(self.api_stats),
                'user_stats': dict(self.user_stats),
                'system_stats': self.system_stats,
                'perf_data': self.perf_data,
                'last_update': datetime.now().isoformat()
            }
            
            with open(self.perf_file_path, 'w') as f:
                json.dump(data, f, indent=2)
            
            logger.info(f"性能数据保存到文件: {self.perf_file_path}")
        except Exception as e:
            logger.error(f"保存性能数据失败: {e}")
    
    def load_performance_data(self):
        """加载性能数据"""
        try:
            if os.path.exists(self.perf_file_path):
                with open(self.perf_file_path, 'r') as f:
                    data = json.load(f)
                
                self.api_stats = defaultdict(lambda: {
                    'count': 0,
                    'total_time': 0,
                    'errors': 0,
                    'avg_time': 0,
                    'max_time': 0,
                    'min_time': 999999
                })
                for endpoint, stats in data.get('api_stats', {}).items():
                    self.api_stats[endpoint] = stats
                
                self.user_stats = defaultdict(lambda: {
                    'requests': 0,
                    'last_active': None,
                    'avg_response_time': 0
                })
                for user_id, stats in data.get('user_stats', {}).items():
                    self.user_stats[user_id] = stats
                
                self.system_stats = data.get('system_stats', {})
                self.perf_data = data.get('perf_data', {
                    'response_times': [],
                    'error_counts': defaultdict(lambda: 0),
                    'hourly_requests': defaultdict(lambda: 0)
                })
                
                logger.info(f"性能数据加载完成")
        except Exception as e:
            logger.error(f"加载性能数据失败: {e}")
    
    def get_api_stats(self):
        """获取API统计"""
        return dict(self.api_stats)
    
    def get_user_stats(self):
        """获取用户统计"""
        return dict(self.user_stats)
    
    def get_system_stats(self):
        """获取系统统计"""
        return self.system_stats
    
    def get_performance_summary(self):
        """获取性能摘要"""
        summary = {
            'system_stats': self.system_stats,
            'api_summary': {}
        }
        
        for endpoint, stats in self.api_stats.items():
            summary['api_summary'][endpoint] = {
                'total_requests': stats['count'],
                'average_response_time': stats['avg_time'],
                'max_response_time': stats['max_time'],
                'min_response_time': stats['min_time'],
                'error_count': stats['errors']
            }
        
        # 计算平均响应时间
        if len(self.perf_data['response_times']) > 0:
            summary['system_stats']['average_response_time'] = sum(self.perf_data['response_times']) / len(self.perf_data['response_times'])
        
        summary['error_distribution'] = dict(self.perf_data['error_counts'])
        summary['hourly_requests'] = dict(self.perf_data['hourly_requests'])
        
        return summary
    
    def reset_stats(self):
        """重置统计"""
        self.api_stats.clear()
        self.user_stats.clear()
        self.perf_data = {
            'response_times': [],
            'error_counts': defaultdict(lambda: 0),
            'hourly_requests': defaultdict(lambda: 0)
        }
        self.system_stats = {
            'total_requests': 0,
            'average_response_time': 0,
            'uptime': datetime.now(),
            'peak_requests_per_minute': 0
        }
        
        logger.info("性能监控数据已重置")

# 全局性能监控实例
performance_monitor = PerformanceMonitor()

# API性能监控装饰器
def monitor_performance(endpoint_name):
    """API性能监控装饰器"""
    def decorator(func):
        async def wrapper(*args, **kwargs):
            start_time = time.time()
            
            try:
                # 执行API函数
                result = await func(*args, **kwargs)
                end_time = time.time()
                
                # 记录请求
                user_id = None
                if kwargs.get('credentials'):
                    try:
                        payload = kwargs['credentials'].payload
                        user_id = payload.get('user_id')
                    except Exception:
                        pass
                
                performance_monitor.record_request(endpoint_name, start_time, end_time, user_id)
                
                return result
                
            except Exception as e:
                end_time = time.time()
                
                # 记录错误
                user_id = None
                if kwargs.get('credentials'):
                    try:
                        payload = kwargs['credentials'].payload
                        user_id = payload.get('user_id')
                    except Exception:
                        pass
                
                error_type = str(type(e).__name__)
                performance_monitor.record_error(endpoint_name, error_type, user_id)
                
                # 重新抛出异常
                raise e
        
        return wrapper
    
    return decorator