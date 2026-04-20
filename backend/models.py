"""
数据库模型定义
"""

from sqlalchemy import create_engine, Column, Integer, String, Text, Float, Boolean, DateTime
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from datetime import datetime

# 创建SQLAlchemy引擎
engine = create_engine('sqlite:///database.sqlite', echo=False)

# 创建基类
Base = declarative_base()

# 创建会话类
Session = sessionmaker(bind=engine)

# 用户模型
class User(Base):
    __tablename__ = 'users'
    
    id = Column(Integer, primary_key=True)
    username = Column(String(100), unique=True, nullable=False)
    email = Column(String(255), unique=True, nullable=False)
    password_hash = Column(String(255), nullable=False)
    learning_style = Column(String(50), default='visual')
    daily_target = Column(Integer, default=10)
    streak_days = Column(Integer, default=0)
    total_words_learned = Column(Integer, default=0)
    created_at = Column(DateTime, default=datetime.now)
    updated_at = Column(DateTime, default=datetime.now, onupdate=datetime.now)

# 单词模型
class Word(Base):
    __tablename__ = 'words'
    
    id = Column(Integer, primary_key=True)
    word = Column(String(100), nullable=False)
    pronunciation = Column(String(200))
    meaning = Column(Text, nullable=False)
    example_sentence = Column(Text)
    difficulty_level = Column(Integer, default=1)  # 1-5
    category = Column(String(50))
    created_at = Column(DateTime, default=datetime.now)

# 学习记录模型
class LearningRecord(Base):
    __tablename__ = 'learning_records'
    
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, nullable=False)
    word_id = Column(Integer, nullable=False)
    learned_at = Column(DateTime, default=datetime.now)
    test_score = Column(Integer, default=0)
    review_count = Column(Integer, default=0)
    mastered = Column(Boolean, default=False)

# 对话历史模型
class DialogHistory(Base):
    __tablename__ = 'dialog_history'
    
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, nullable=False)
    dialog_type = Column(String(50))  # learning, encouragement, greeting
    dialog_content = Column(Text, nullable=False)
    ai_response = Column(Text, nullable=False)
    user_feedback = Column(Integer, default=3)  # 1-5
    emotion_detected = Column(String(50))
    created_at = Column(DateTime, default=datetime.now)

# 用户进度模型
class UserProgress(Base):
    __tablename__ = 'user_progress'
    
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, nullable=False)
    total_words_learned = Column(Integer, default=0)
    daily_words_learned = Column(Integer, default=0)
    streak_days = Column(Integer, default=0)
    average_score = Column(Float, default=0.0)
    last_active_date = Column(DateTime)
    updated_at = Column(DateTime, default=datetime.now, onupdate=datetime.now)

# 创建所有表
def create_tables():
    """创建所有数据库表"""
    Base.metadata.create_all(engine)
    
# 初始化数据库
def init_db():
    """初始化数据库"""
    create_tables()
    print("Database tables created successfully")

# 获取会话
def get_session():
    """获取数据库会话"""
    return Session()

# 关闭会话
def close_session(session):
    """关闭数据库会话"""
    session.close()