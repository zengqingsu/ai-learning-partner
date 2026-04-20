"""
缓存控制中间件 - 添加缓存头
"""

from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware

class CacheControlMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        response = await call_next(request)
        
        # 静态资源缓存1小时
        if request.url.path.startswith("/static") or request.url.path.endswith(".js"):
            response.headers["Cache-Control"] = "public, max-age=3600"
        # API请求不缓存
        elif request.url.path.startswith("/api"):
            response.headers["Cache-Control"] = "no-cache, no-store"
        # 其他请求缓存5分钟
        else:
            response.headers["Cache-Control"] = "public, max-age=300"
        
        return response