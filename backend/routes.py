"""
API路由定义
"""

from fastapi import APIRouter, HTTPException, Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
import jwt
from datetime import datetime, timedelta

router = APIRouter()
security = HTTPBearer()

# 延迟导入，避免初始化错误
def get_db():
    from simple_database import SimpleDatabase
    return SimpleDatabase()

def get_ai():
    from ai_dialog import AIDialog
    return AIDialog()

def get_config():
    from config import SECRET_KEY, ALGORITHM
    return SECRET_KEY, ALGORITHM

# JWT认证
def verify_token(token: str):
    """验证JWT token"""
    SECRET_KEY, ALGORITHM = get_config()
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return payload
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="Token expired")
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=401, detail="Invalid token")

# 用户注册
@router.post("/users/register")
async def register_user(user_data: dict):
    """用户注册"""
    username = user_data.get('username')
    email = user_data.get('email')
    password = user_data.get('password')
    
    if not username or not email or not password:
        raise HTTPException(status_code=400, detail="Missing required fields")
    
    # 使用密码哈希
    from password_hash import hash_password
    password_hash = hash_password(password)
    
    # 检查用户名是否已存在
    db = get_db()
    existing_user = db.get_user_by_username(username)
    if existing_user:
        raise HTTPException(status_code=400, detail="Username already exists")
    
    # 插入用户
    user_id = db.insert_user(username, email, password_hash)
    
    # 生成JWT token
    SECRET_KEY, ALGORITHM = get_config()
    token_data = {
        "user_id": user_id,
        "username": username,
        "email": email,
        "exp": datetime.now() + timedelta(days=7)
    }
    token = jwt.encode(token_data, SECRET_KEY, algorithm=ALGORITHM)
    
    return {
        "user_id": user_id,
        "username": username,
        "email": email,
        "token": token
    }

# 用户登录
@router.post("/users/login")
async def login_user(credentials: dict):
    """用户登录"""
    username = credentials.get('username')
    password = credentials.get('password')
    
    if not username or not password:
        raise HTTPException(status_code=400, detail="Missing required fields")
    
    # 获取用户
    db = get_db()
    user = db.get_user_by_username(username)
    if not user:
        raise HTTPException(status_code=401, detail="User not found")
    
    # 验证密码
    from password_hash import verify_password
    if not verify_password(password, user[3]):
        raise HTTPException(status_code=401, detail="Invalid password")
    
    # 生成JWT token
    SECRET_KEY, ALGORITHM = get_config()
    token_data = {
        "user_id": user[0],
        "username": user[1],
        "email": user[2],
        "exp": datetime.now() + timedelta(days=7)
    }
    token = jwt.encode(token_data, SECRET_KEY, algorithm=ALGORITHM)
    
    return {
        "user_id": user[0],
        "username": user[1],
        "email": user[2],
        "token": token
    }

# 获取用户信息
@router.get("/users/profile")
async def get_user_profile(
    credentials: HTTPAuthorizationCredentials = Depends(security)
):
    """获取用户信息"""
    payload = verify_token(credentials.credentials)
    
    db = get_db()
    user = db.get_user_by_username(payload.get('username'))
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    return {
        "username": user[1],
        "email": user[2],
        "learning_style": user[4],
        "daily_target": user[5],
        "streak_days": user[6],
        "total_words_learned": user[7]
    }

# 获取每日单词
@router.get("/words/daily")
async def get_daily_words(
    credentials: HTTPAuthorizationCredentials = Depends(security)
):
    """获取每日单词"""
    payload = verify_token(credentials.credentials)
    
    db = get_db()
    words = db.get_daily_words(10)
    
    result = []
    for word in words:
        result.append({
            "id": word[0],
            "word": word[1],
            "pronunciation": word[2],
            "meaning": word[3],
            "example_sentence": word[4],
            "difficulty_level": word[5],
            "category": word[6]
        })
    
    return {
        "words": result,
        "count": len(result),
        "timestamp": datetime.now().isoformat()
    }

# 单词测试
@router.post("/words/test")
async def submit_word_test(
    test_data: dict,
    credentials: HTTPAuthorizationCredentials = Depends(security)
):
    """单词测试"""
    payload = verify_token(credentials.credentials)
    user_id = payload.get('user_id')
    
    word_id = test_data.get('word_id')
    test_type = test_data.get('test_type')
    answers = test_data.get('answers')
    
    if not word_id or not test_type:
        raise HTTPException(status_code=400, detail="Missing required fields")
    
    # TODO: 实际的测试评分逻辑
    score = 85
    
    # 保存学习记录
    db = get_db()
    record_id = db.insert_learning_record(user_id, word_id, score)
    
    return {
        "record_id": record_id,
        "word_id": word_id,
        "score": score,
        "correct": True if score > 60 else False
    }

# 学习对话（带记忆功能）
@router.post("/dialog/learn")
async def learning_dialog(
    dialog_data: dict,
    credentials: HTTPAuthorizationCredentials = Depends(security)
):
    """学习对话"""
    payload = verify_token(credentials.credentials)
    user_id = payload.get('user_id')
    
    user_input = dialog_data.get('input')
    current_word = dialog_data.get('word')
    word_meaning = dialog_data.get('meaning')
    
    if not user_input:
        raise HTTPException(status_code=400, detail="Missing user input")
    
    context = {
        'word': current_word,
        'meaning': word_meaning
    }
    
    ai = get_ai()
    response_data = ai.process_dialog_with_memory(user_input, user_id, context)
    
    return {
        "response": response_data['response'],
        "dialog_type": response_data['dialog_type'],
        "emotion": response_data['emotion'],
        "has_history": response_data['has_history'],
        "dialog_id": response_data['dialog_id']
    }

async def advanced_learning_dialog(
    dialog_data: dict,
    credentials: HTTPAuthorizationCredentials = Depends(security)
):
    """增强学习对话（包含记忆和情感识别）"""
    payload = verify_token(credentials.credentials)
    user_id = payload.get('user_id')
    
    user_input = dialog_data.get('input')
    current_word = dialog_data.get('word')
    word_meaning = dialog_data.get('meaning')
    
    if not user_input:
        raise HTTPException(status_code=400, detail="Missing user input")
    
    context = {
        'word': current_word,
        'meaning': word_meaning
    }
    
    ai = get_ai()
    response_data = ai.process_dialog_with_memory(user_input, user_id, context)
    
    # 保存对话历史
    db = get_db()
    dialog_id = db.insert_dialog(
        user_id,
        response_data['dialog_type'],
        user_input,
        response_data['response']
    )
    
    return {
        "response": response_data['response'],
        "dialog_type": response_data['dialog_type'],
        "emotion": response_data['emotion'],
        "has_history": response_data['has_history'],
        "dialog_id": dialog_id
    }

# 获取学习进度
@router.get("/words/progress")
async def get_word_progress(
    credentials: HTTPAuthorizationCredentials = Depends(security)
):
    """获取学习进度"""
    payload = verify_token(credentials.credentials)
    user_id = payload.get('user_id')
    
    # TODO: 实际的进度计算
    total_words = 10
    daily_words = 5
    streak_days = 3
    
    return {
        "total_words_learned": total_words,
        "daily_words_learned": daily_words,
        "streak_days": streak_days,
        "average_score": 85
    }

# 欢迎信息
@router.get("/welcome")
async def welcome_message():
    """欢迎信息"""
    return {
        "message": "Welcome to AI Learning Partner MVP!",
        "description": "A system to help you learn words with AI companionship.",
        "features": ["Daily words", "Word tests", "AI conversations", "Progress tracking"],
        "timestamp": datetime.now().isoformat()
    }

# 获取对话历史
@router.get("/dialog/history")
async def get_dialog_history(
    credentials: HTTPAuthorizationCredentials = Depends(security)
):
    """获取对话历史"""
    payload = verify_token(credentials.credentials)
    user_id = payload.get('user_id')
    
    # 从数据库获取对话历史
    db = get_db()
    cursor = db.connection.cursor()
    cursor.execute(
        '''SELECT dialog_type, dialog_content, ai_response, emotion_detected, created_at 
           FROM dialog_history 
           WHERE user_id = ? 
           ORDER BY created_at DESC 
           LIMIT 50'''
        , (user_id,)
    )
    
    rows = cursor.fetchall()
    
    history = []
    for row in rows:
        history.append({
            "dialog_type": row[0],
            "user_input": row[1],
            "ai_response": row[2],
            "emotion_detected": row[3],
            "timestamp": row[4]
        })
    
    return {
        "dialog_history": history,
        "total_count": len(history),
        "user_id": user_id
    }

# 系统统计
@router.get("/stats")
async def system_stats():
    """系统统计信息"""
    # TODO: 获取实际统计数据
    db = get_db()
    cursor = db.connection.cursor()
    
    # 获取统计数据
    cursor.execute("SELECT COUNT(*) FROM users")
    user_count = cursor.fetchone()[0]
    
    cursor.execute("SELECT COUNT(*) FROM words")
    word_count = cursor.fetchone()[0]
    
    cursor.execute("SELECT COUNT(*) FROM dialog_history")
    dialogue_count = cursor.fetchone()[0]
    
    return {
        "version": "1.0.0",
        "users": user_count,
        "words": word_count,
        "dialogues": dialogue_count,
        "timestamp": datetime.now().isoformat()
    }