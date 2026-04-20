"""
API版本控制 - 支持多版本API
"""

from fastapi import APIRouter, HTTPException
from datetime import datetime

# 版本信息
API_VERSION = "1.0.0"
API_VERSION_HISTORY = [
    {"version": "1.0.0", "status": "current", "released": "2026-03-26"},
    {"version": "0.9.0", "status": "deprecated", "released": "2026-03-01"},
]

# 健康检查路由
health_router = APIRouter()

@health_router.get("/health")
async def health_check():
    """健康检查"""
    return {
        "status": "healthy",
        "version": API_VERSION,
        "timestamp": datetime.now().isoformat(),
        "services": {
            "database": "ok",
            "api": "ok"
        }
    }

@health_router.get("/health/detailed")
async def detailed_health_check():
    """详细健康检查"""
    import sqlite3
    import os
    
    db_status = "ok"
    db_size = 0
    
    # 检查数据库
    db_path = "database.sqlite"
    if os.path.exists(db_path):
        db_size = os.path.getsize(db_path)
        try:
            conn = sqlite3.connect(db_path)
            conn.execute("SELECT 1")
            conn.close()
        except:
            db_status = "error"
    
    return {
        "status": "healthy" if db_status == "ok" else "degraded",
        "version": API_VERSION,
        "timestamp": datetime.now().isoformat(),
        "uptime": "running",
        "services": {
            "database": db_status,
            "api": "ok"
        },
        "metrics": {
            "database_size_bytes": db_size
        }
    }

@health_router.get("/version")
async def get_version():
    """获取API版本信息"""
    return {
        "current_version": API_VERSION,
        "history": API_VERSION_HISTORY,
        "timestamp": datetime.now().isoformat()
    }