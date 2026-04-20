#!/usr/bin/env python3
"""
AI Learning Partner MVP - FastAPI后端主应用
"""

import os
from fastapi import FastAPI, HTTPException, Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from fastapi.middleware.cors import CORSMiddleware
from datetime import datetime

# 导入路由
from routes import router
from config import SECRET_KEY
from health_check import health_router
from request_logging import RequestLoggingMiddleware
from cache_control import CacheControlMiddleware

# 应用初始化
app = FastAPI(
    title="AI Learning Partner",
    description="MVP版本 - AI学习伙伴系统",
    version="1.0.0"
)

# CORS配置
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:3001", "*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 请求日志中间件
app.add_middleware(RequestLoggingMiddleware)

# 缓存控制中间件
app.add_middleware(CacheControlMiddleware)

# 注册路由
app.include_router(router, prefix="/api")
app.include_router(health_router)

# 健康检查接口
@app.get("/")
async def root():
    """健康检查接口"""
    return {
        "status": "healthy",
        "message": "AI Learning Partner API",
        "timestamp": datetime.now().isoformat()
    }

# 欢迎信息
@app.get("/welcome")
async def welcome_message():
    """欢迎信息"""
    return {
        "message": "Welcome to AI Learning Partner MVP!",
        "description": "A system to help you learn words with AI companionship.",
        "features": ["Daily words", "Word tests", "AI conversations", "Progress tracking"],
        "timestamp": datetime.now().isoformat()
    }

# 应用信息
@app.get("/api/info")
async def app_info():
    """应用信息"""
    return {
        "name": "AI Learning Partner",
        "version": "1.0.0",
        "author": "AI Learning Partner Team",
        "license": "MIT",
        "description": "MVP version - AI learning companion system"
    }

if __name__ == "__main__":
    """启动应用"""
    import uvicorn
    uvicorn.run(
        app,
        host="0.0.0.0",
        port=8000,
        log_level="info"
    )