# API接口设计文档

## API基础架构

### FastAPI框架配置
```python
from fastapi import FastAPI, HTTPException, Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
import jwt
import os

app = FastAPI()
security = HTTPBearer()

# JWT配置
SECRET_KEY = os.getenv("SECRET_KEY")
ALGORITHM = "HS256"

# 数据库依赖
async def get_db():
    # 数据库连接管理
    pass
```

## 用户管理API

### 用户注册接口
```python
@app.post("/api/users/register")
async def register_user(user_data: dict):
    """
    用户注册
    参数: username, email, password
    返回: user_id, token
    """
    # 验证用户名和邮箱
    # 密码加密
    # 创建用户记录
    # 生成JWT token
    return {"user_id": user_id, "token": token}
```

### 用户登录接口
```python
@app.post("/api/users/login")
async def login_user(credentials: dict):
    """
    用户登录
    参数: username, password
    返回: user_id, token
    """
    # 验证用户名和密码
    # 生成JWT token
    # 返回用户信息
    return {"user_id": user_id, "token": token}
```

### 用户信息接口
```python
@app.get("/api/users/profile")
async def get_user_profile(
    credentials: HTTPAuthorizationCredentials = Depends(security)
):
    """
    获取用户信息
    返回: username, email, learning_style, daily_target
    """
    # 验证JWT token
    # 获取用户信息
    return user_profile
```

### 用户设置接口
```python
@app.put("/api/users/settings")
async def update_user_settings(
    settings: dict,
    credentials: HTTPAuthorizationCredentials = Depends(security)
):
    """
    更新用户设置
    参数: learning_style, daily_target
    返回: updated settings
    """
    # 验证JWT token
    # 更新用户设置
    return updated_settings
```

## 单词管理API

### 获取每日单词接口
```python
@app.get("/api/words/daily")
async def get_daily_words(
    credentials: HTTPAuthorizationCredentials = Depends(security)
):
    """
    获取每日推送单词
    返回: list of words with pronunciation, meaning, example
    """
    # 验证JWT token
    # 获取用户学习进度
    # 根据进度选择单词
    # 返回单词列表
    return daily_words
```

### 获取单词详情接口
```python
@app.get("/api/words/{word_id}")
async def get_word_detail(
    word_id: int,
    credentials: HTTPAuthorizationCredentials = Depends(security)
):
    """
    获取单词详情
    返回: word, pronunciation, meaning, example
    """
    # 验证JWT token
    # 查询单词信息
    return word_detail
```

### 提交单词测试接口
```python
@app.post("/api/words/test")
async submit_word_test(
    test_data: dict,
    credentials: HTTPAuthorizationCredentials = Depends(security)
):
    """
    提交单词测试
    参数: word_id, test_type, answers
    返回: test_score, corrections
    """
    # 验证JWT token
    # 验证测试答案
    # 计算测试分数
    # 保存测试记录
    return {"score": score, "corrections": corrections}
```

### 获取学习进度接口
```python
@app.get("/api/words/progress")
async def get_word_progress(
    credentials: HTTPAuthorizationCredentials = Depends(security)
):
    """
    获取单词学习进度
    返回: total_words_learned, daily_words_learned, streak_days
    """
    # 验证JWT token
    # 查询用户学习记录
    # 计算学习进度
    return progress_data
```

## 对话管理API

### 学习对话接口
```python
@app.post("/api/dialog/learn")
async def learning_dialog(
    dialog_data: dict,
    credentials: HTTPAuthorizationCredentials = Depends(security)
):
    """
    学习对话
    参数: user_input, current_word_id
    返回: ai_response, dialog_type
    """
    # 验证JWT token
    # 分析用户输入
    # 选择对话模板
    # 生成AI回应
    return {"response": response, "type": dialog_type}
```

### 鼓励对话接口
```python
@app.post("/api/dialog/encourage")
async def encouragement_dialog(
    dialog_data: dict,
    credentials: HTTPAuthorizationCredentials = Depends(security)
):
    """
    鼓励对话
    参数: user_input, user_progress
    返回: ai_response, dialog_type
    """
    # 验证JWT token
    # 分析用户进步情况
    # 选择鼓励模板
    # 生成鼓励回应
    return {"response": response, "type": dialog_type}
```

### 询问进度对话接口
```python
@app.post("/api/dialog/inquire")
async def inquiry_dialog(
    dialog_data: dict,
    credentials: HTTPAuthorizationCredentials = Depends(security)
):
    """
    询问进度对话
    参数: user_input
    返回: ai_response, progress_data
    """
    # 验证JWT token
    # 查询用户学习进度
    # 生成进度报告
    # 生成AI回应
    return {"response": response, "progress": progress_data}
```

### 获取对话历史接口
```python
@app.get("/api/dialog/history")
async def get_dialog_history(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    limit: int = 10
):
    """
    获取对话历史
    返回: list of dialog records
    """
    # 验证JWT token
    # 查询对话历史
    return dialog_history
```

## 学习记录API

### 记录学习进度接口
```python
@app.post("/api/learning/record")
async def record_learning(
    learning_data: dict,
    credentials: HTTPAuthorizationCredentials = Depends(security)
):
    """
    记录学习进度
    参数: word_id, learned_status
    返回: learning_record_id
    """
    # 验证JWT token
    # 记录学习状态
    return {"record_id": record_id}
```

### 获取学习记录接口
```python
@app.get("/api/learning/history")
async def get_learning_history(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    limit: int = 20
):
    """
    获取学习历史
    返回: list of learning records
    """
    # 验证JWT token
    # 查询学习历史
    return learning_history
```

### 更新学习记录接口
```python
@app.put("/api/learning/update")
async def update_learning_record(
    update_data: dict,
    credentials: HTTPAuthorizationCredentials = Depends(security)
):
    """
    更新学习记录
    参数: record_id, new_status
    返回: updated_record
    """
    # 验证JWT token
    # 更新学习记录
    return updated_record
```

## 系统管理API

### 健康检查接口
```python
@app.get("/api/health")
async def health_check():
    """
    系统健康检查
    返回: system status
    """
    # 检查数据库连接
    # 检查AI服务状态
    return {"status": "healthy", "timestamp": timestamp}
```

### 统计接口
```python
@app.get("/api/stats")
async def get_system_stats(
    credentials: HTTPAuthorizationCredentials = Depends(security)
):
    """
    获取系统统计
    返回: user_count, daily_activity, learning_rate
    """
    # 验证JWT token
    # 计算系统统计
    return system_stats
```

## API错误处理

### 错误响应格式
```json
{
  "error": "error code",
  "message": "error description",
  "details": "additional information"
}
```

### 常见错误类型
```python
class ErrorCode:
    USER_NOT_FOUND = "USER_NOT_FOUND"
    WORD_NOT_FOUND = "WORD_NOT_FOUND"
    TEST_FAILED = "TEST_FAILED"
    INVALID_TOKEN = "INVALID_TOKEN"
    MISSING_PARAMETER = "MISSING_PARAMETER"
    DATABASE_ERROR = "DATABASE_ERROR"
```

## API认证机制

### JWT认证流程
```python
def verify_token(token: str):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return payload
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="Token expired")
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=401, detail="Invalid token")
```

### 认证中间件
```python
@app.middleware("http")
async def add_cors_headers(request, call_next):
    response = await call_next(request)
    response.headers["Access-Control-Allow-Origin"] = "*"
    response.headers["Access-Control-Allow-Methods"] = "*"
    response.headers["Access-Control-Allow-Headers"] = "*"
    return response
```

## API性能优化

### 缓存机制
```python
# Redis缓存配置
redis_client = redis.Redis(
    host=os.getenv("REDIS_HOST"),
    port=os.getenv("REDIS_PORT"),
    password=os.getenv("REDIS_PASSWORD")
)

# 缓存单词数据
async def get_words_with_cache():
    cache_key = "daily_words_cache"
    cached_words = redis_client.get(cache_key)
    
    if cached_words:
        return json.loads(cached_words)
    
    words = fetch_words_from_db()
    redis_client.set(cache_key, json.dumps(words), ex=3600)
    
    return words
```

### 数据库连接池
```python
async def get_db_connection():
    # 使用连接池
    return await db_pool.acquire()
```

### API响应压缩
```python
@app.middleware("http")
async def compress_response(request, call_next):
    response = await call_next(request)
    
    # 压缩JSON响应
    if "application/json" in response.headers.get("content-type", ""):
        compressed_data = json.dumps(response.body, separators=(",", ":"))
        response.body = compressed_data
    
    return response
```

## API测试用例

### 单元测试示例
```python
async def test_user_register():
    # 测试用户注册
    test_data = {
        "username": "testuser",
        "email": "test@example.com",
        "password": "password123"
    }
    
    response = await register_user(test_data)
    assert response["user_id"] != None
    assert response["token"] != None
```

### 集成测试示例
```python
async def test_daily_words():
    # 测试每日单词获取
    token = "valid_token"
    
    response = await get_daily_words(token)
    assert len(response) == 10  # 每天10个单词
    assert all(word["meaning"] != None for word in response)
```

### 性能测试示例
```python
async def test_api_performance():
    # 测试API响应时间
    start_time = time.time()
    
    for i in range(100):
        await get_daily_words("test_token")
    
    end_time = time.time()
    average_time = (end_time - start_time) / 100
    
    assert average_time < 0.5  # 平均响应时间应小于0.5秒
```

## API部署配置

### Docker部署配置
```yaml
version: '3'
services:
  api:
    image: fastapi-app
    ports:
      - "8000:8000"
    environment:
      - DATABASE_URL=${DATABASE_URL}
      - REDIS_URL=${REDIS_URL}
      - SECRET_KEY=${SECRET_KEY}
```

### 环境变量配置
```bash
# API配置
DATABASE_URL=postgresql://user:password@localhost:5432/database
REDIS_URL=redis://localhost:6379
SECRET_KEY=your_secret_key

# AI服务配置
OPENAI_API_KEY=your_openai_key
```

---

**API负责人**：机器人
**API开发时间**：第2-3周完成基础API
**API测试时间**：第5-6周完成测试