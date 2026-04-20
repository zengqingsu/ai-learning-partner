"""
请求日志中间件 - 记录所有API请求
"""

import time
import logging
from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware

logger = logging.getLogger('api')

class RequestLoggingMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        # 记录请求开始时间
        start_time = time.time()
        
        # 获取请求信息
        method = request.method
        path = request.url.path
        client_ip = request.client.host
        
        # 处理请求
        response = await call_next(request)
        
        # 计算请求耗时
        duration = time.time() - start_time
        
        # 记录日志
        logger.info(
            f"{method} {path} - {response.status_code} - "
            f"{duration*1000:.2f}ms - IP: {client_ip}"
        )
        
        return response