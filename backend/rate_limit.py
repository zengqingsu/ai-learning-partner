"""
请求限流中间件 - 防止API滥用
"""

import time
from collections import defaultdict
from fastapi import HTTPException, Request
from starlette.middleware.base import BaseHTTPMiddleware

class RateLimitMiddleware(BaseHTTPMiddleware):
    def __init__(self, app, calls=100, period=60):
        super().__init__(app)
        self.calls = calls  # 最大请求数
        self.period = period  # 时间周期(秒)
        self.requests = defaultdict(list)
    
    async def dispatch(self, request: Request, call_next):
        # 获取客户端IP
        client_ip = request.client.host
        
        # 获取当前时间
        now = time.time()
        
        # 清理过期请求记录
        self.requests[client_ip] = [
            t for t in self.requests[client_ip] 
            if now - t < self.period
        ]
        
        # 检查请求次数
        if len(self.requests[client_ip]) >= self.calls:
            raise HTTPException(
                status_code=429, 
                detail="Too many requests. Please try again later."
            )
        
        # 记录请求
        self.requests[client_ip].append(now)
        
        # 继续处理请求
        response = await call_next(request)
        return response

# 简单的装饰器限流
class RateLimiter:
    def __init__(self, max_calls=100, period=60):
        self.max_calls = max_calls
        self.period = period
        self.calls = defaultdict(list)
    
    def is_allowed(self, key: str) -> bool:
        """检查是否允许请求"""
        now = time.time()
        self.calls[key] = [t for t in self.calls[key] if now - t < self.period]
        
        if len(self.calls[key]) >= self.max_calls:
            return False
        
        self.calls[key].append(now)
        return True

# 全局限流器
rate_limiter = RateLimiter(max_calls=100, period=60)