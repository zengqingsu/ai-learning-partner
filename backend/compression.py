"""
API响应压缩 - 使用gzip压缩
"""

from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.responses import Response
import gzip
import io

class CompressionMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        response = await call_next(request)
        
        # 检查客户端是否接受gzip压缩
        accept_encoding = request.headers.get("Accept-Encoding", "")
        
        if "gzip" in accept_encoding and response.status_code < 400:
            # 获取响应内容
            body = b""
            if hasattr(response, "body"):
                body = response.body
            
            # 压缩内容
            if len(body) > 500:  # 只压缩大于500字节的响应
                compressed = gzip.compress(body)
                
                # 返回压缩后的响应
                return Response(
                    content=compressed,
                    status_code=response.status_code,
                    headers={
                        **response.headers,
                        "Content-Encoding": "gzip",
                        "Content-Length": str(len(compressed))
                    }
                )
        
        return response