"""
会话管理 - JWT token刷新和会话验证
"""

import jwt
from datetime import datetime, timedelta
from fastapi import HTTPException
from config import SECRET_KEY, ALGORITHM

class SessionManager:
    def __init__(self):
        self.active_sessions = {}  # user_id -> session_info
    
    def create_session(self, user_id: int, username: str, email: str) -> dict:
        """创建新会话"""
        # 生成访问token
        access_token = self._generate_token(user_id, username, email, expires_delta=timedelta(hours=1))
        
        # 生成刷新token
        refresh_token = self._generate_token(user_id, username, email, expires_delta=timedelta(days=7))
        
        session_info = {
            "user_id": user_id,
            "username": username,
            "email": email,
            "created_at": datetime.now().isoformat(),
            "access_token": access_token,
            "refresh_token": refresh_token
        }
        
        self.active_sessions[user_id] = session_info
        return session_info
    
    def _generate_token(self, user_id: int, username: str, email: str, expires_delta) -> str:
        """生成JWT token"""
        payload = {
            "user_id": user_id,
            "username": username,
            "email": email,
            "exp": datetime.now() + expires_delta,
            "iat": datetime.now()
        }
        return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)
    
    def refresh_access_token(self, refresh_token: str) -> dict:
        """刷新访问token"""
        try:
            payload = jwt.decode(refresh_token, SECRET_KEY, algorithms=[ALGORITHM])
            user_id = payload.get("user_id")
            username = payload.get("username")
            email = payload.get("email")
            
            # 生成新的访问token
            new_access_token = self._generate_token(user_id, username, email, expires_delta=timedelta(hours=1))
            
            return {
                "access_token": new_access_token,
                "token_type": "bearer"
            }
        except jwt.ExpiredSignatureError:
            raise HTTPException(status_code=401, detail="Refresh token expired")
        except jwt.InvalidTokenError:
            raise HTTPException(status_code=401, detail="Invalid refresh token")
    
    def validate_session(self, user_id: int) -> bool:
        """验证会话是否有效"""
        return user_id in self.active_sessions
    
    def logout(self, user_id: int):
        """退出登录"""
        if user_id in self.active_sessions:
            del self.active_sessions[user_id]
    
    def get_session_info(self, user_id: int) -> dict:
        """获取会话信息"""
        return self.active_sessions.get(user_id)

# 全局会话管理器
session_manager = SessionManager()