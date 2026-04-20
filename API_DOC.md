# AI Learning Partner API 文档

## 基础信息
- 基础URL: `http://localhost:8000`
- 认证方式: Bearer Token (JWT)

## 公开接口

### 健康检查
```
GET /health
```
响应:
```json
{
  "status": "healthy",
  "version": "1.0.0",
  "timestamp": "2026-04-01T22:52:06.208311",
  "services": {"database": "ok", "api": "ok"}
}
```

### 欢迎信息
```
GET /welcome
```

### 系统统计
```
GET /api/stats
```

## 需要认证的接口

### 用户注册
```
POST /api/users/register
Content-Type: application/json

{
  "username": "your_username",
  "email": "your@email.com",
  "password": "your_password"
}
```

### 用户登录
```
POST /api/users/login
Content-Type: application/json

{
  "username": "your_username",
  "password": "your_password"
}
```

### 获取用户信息
```
GET /api/users/profile
Headers: Authorization: Bearer <token>
```

### 获取每日单词
```
GET /api/words/daily
Headers: Authorization: Bearer <token>
```

### 获取学习进度
```
GET /api/words/progress
Headers: Authorization: Bearer <token>
```

### 单词测试
```
POST /api/words/test
Headers: Authorization: Bearer <token>
Content-Type: application/json

{
  "word_id": 1,
  "test_type": "multiple_choice",
  "answers": {}
}
```

### AI学习对话
```
POST /api/dialog/learn
Headers: Authorization: Bearer <token>
Content-Type: application/json

{
  "input": "Hello, I want to learn new words"
}
```

### 获取对话历史
```
GET /api/dialog/history
Headers: Authorization: Bearer <token>
```

## 响应示例

### 登录成功
```json
{
  "user_id": 4,
  "username": "test",
  "email": "test@example.com",
  "token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
}
```

### 每日单词
```json
{
  "words": [
    {
      "id": 1,
      "word": "collaborate",
      "pronunciation": "/kəˈlæbəreɪt/",
      "meaning": "合作",
      "example_sentence": "Let's collaborate on this project.",
      "difficulty_level": 2,
      "category": "business"
    }
  ],
  "count": 10,
  "timestamp": "2026-04-01T22:00:00"
}
```

## 错误响应

### 401 Unauthorized
```json
{"detail": "Invalid token"}
```

### 400 Bad Request
```json
{"detail": "Missing required fields"}
```

### 429 Too Many Requests
```json
{"detail": "Too many requests. Please try again later."}
```