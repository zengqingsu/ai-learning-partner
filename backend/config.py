"""
配置文件
"""

import os

# 数据库配置
DATABASE_URL = "sqlite:///database.sqlite"

# OpenAI API配置
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "your_api_key_here")

# JWT配置
SECRET_KEY = os.getenv("SECRET_KEY", "default_secret_key")
ALGORITHM = "HS256"

# 单词配置
DAILY_WORD_COUNT = 10
WORD_DIFFICULTY_DEFAULT = 1
WORD_CATEGORY_DEFAULT = "general"

# 学习配置
DEFAULT_DAILY_TARGET = 10
DEFAULT_LEARNING_STYLE = "visual"

# 对话配置
MAX_DIALOG_HISTORY = 100
EMOTION_KEYWORDS = {
    "positive": ["happy", "excited", "good", "great", "wonderful", "awesome"],
    "negative": ["sad", "disappointed", "bad", "difficult", "hard", "challenge"],
    "neutral": ["okay", "fine", "alright", "so-so", "neither"]
}

# API配置
API_HOST = "localhost"
API_PORT = 8000
API_BASE_URL = f"http://{API_HOST}:{API_PORT}"