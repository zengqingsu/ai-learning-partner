"""
性能监控路由
"""

from fastapi import APIRouter, HTTPException
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from datetime import datetime
import os

router = APIRouter()
security = HTTPBearer()

# 延迟导入
def get_monitor():
    from monitoring import performance_monitor
    return performance_monitor

# 获取性能数据
@router.get("/monitoring")
async def get_performance_data():
    """获取性能监控数据"""
    monitor = get_monitor()
    
    return {
        "version": "1.0.0",
        "timestamp": datetime.now().isoformat(),
        "performance_summary": monitor.get_performance_summary(),
        "api_stats": monitor.get_api_stats(),
        "user_stats": monitor.get_user_stats(),
        "system_stats": monitor.get_system_stats()
    }

# 获取实时监控数据
@router.get("/monitoring/live")
async def get_live_monitoring_data():
    """获取实时性能监控数据"""
    monitor = get_monitor()
    
    # 加载最新的性能文件
    monitor.load_performance_data()
    
    summary = monitor.get_performance_summary()
    
    # 计算当前性能指标
    current_stats = {
        "uptime": (datetime.now() - monitor.system_stats['uptime']).total_seconds(),
        "total_requests": monitor.system_stats['total_requests'],
        "average_response_time": monitor.system_stats['average_response_time'],
        "peak_requests_per_minute": monitor.system_stats['peak_requests_per_minute'],
        "active_users": len(monitor.user_stats.keys()),
        "most_active_endpoint": max(monitor.api_stats.items(), key=lambda x: x[1]['count'])[0],
        "highest_error_rate": max(monitor.api_stats.items(), key=lambda x: x[1]['errors'])[0] if monitor.api_stats else None
    }
    
    return {
        "timestamp": datetime.now().isoformat(),
        "current_stats": current_stats,
        "performance_summary": summary
    }

# 重置监控数据
@router.post("/monitoring/reset")
async def reset_performance_data():
    """重置性能监控数据"""
    monitor = get_monitor()
    monitor.reset_stats()
    
    return {
        "message": "Performance monitoring data reset successfully",
        "timestamp": datetime.now().isoformat()
    }

# 导出性能数据
@router.get("/monitoring/export")
async def export_performance_data():
    """导出性能监控数据"""
    monitor = get_monitor()
    monitor.save_performance_data()
    
    if os.path.exists("performance_data.json"):
        with open("performance_data.json", 'r') as f:
            data = json.load(f)
        
        return {
            "status": "success",
            "data": data,
            "timestamp": datetime.now().isoformat()
        }
    else:
        return {
            "status": "no_data",
            "message": "No performance data available",
            "timestamp": datetime.now().isoformat()
        }