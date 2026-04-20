"""
简化数据库系统（不使用SQLAlchemy）
"""

import sqlite3
import json
from datetime import datetime

class SimpleDatabase:
    def __init__(self):
        self.connection = sqlite3.connect('database.sqlite')
        # 不在这里创建表格，假设表格已经存在
    
    def create_tables(self):
        """创建基础表格"""
        cursor = self.connection.cursor()
        
        # 用户表
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                email TEXT UNIQUE NOT NULL,
                password_hash TEXT NOT NULL,
                learning_style TEXT DEFAULT 'visual',
                daily_target INTEGER DEFAULT 10,
                streak_days INTEGER DEFAULT 0,
                total_words_learned INTEGER DEFAULT 0,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # 单词表
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS words (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                word TEXT NOT NULL,
                pronunciation TEXT,
                meaning TEXT NOT NULL,
                example_sentence TEXT,
                difficulty_level INTEGER DEFAULT 1,
                category TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # 学习记录表
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS learning_records (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                word_id INTEGER NOT NULL,
                learned_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                test_score INTEGER DEFAULT 0,
                review_count INTEGER DEFAULT 0,
                mastered BOOLEAN DEFAULT FALSE
            )
        ''')
        
        # 对话历史表
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS dialog_history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                dialog_type TEXT,
                dialog_content TEXT NOT NULL,
                ai_response TEXT NOT NULL,
                user_feedback INTEGER DEFAULT 3,
                emotion_detected TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        self.connection.commit()
        print("Tables created successfully")
    
    def insert_user(self, username, email, password_hash):
        """插入用户"""
        cursor = self.connection.cursor()
        cursor.execute('''
            INSERT INTO users (username, email, password_hash)
            VALUES (?, ?, ?)
        ''', (username, email, password_hash))
        self.connection.commit()
        return cursor.lastrowid
    
    def insert_word(self, word_data):
        """插入单词"""
        cursor = self.connection.cursor()
        cursor.execute('''
            INSERT INTO words (word, pronunciation, meaning, example_sentence, difficulty_level, category)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (
            word_data['word'],
            word_data['pronunciation'],
            word_data['meaning'],
            word_data['example_sentence'],
            word_data['difficulty_level'],
            word_data['category']
        ))
        self.connection.commit()
        return cursor.lastrowid
    
    def insert_learning_record(self, user_id, word_id, test_score=0):
        """插入学习记录"""
        cursor = self.connection.cursor()
        cursor.execute('''
            INSERT INTO learning_records (user_id, word_id, test_score)
            VALUES (?, ?, ?)
        ''', (user_id, word_id, test_score))
        self.connection.commit()
        return cursor.lastrowid
    
    def insert_dialog(self, user_id, dialog_type, dialog_content, ai_response):
        """插入对话历史"""
        cursor = self.connection.cursor()
        cursor.execute('''
            INSERT INTO dialog_history (user_id, dialog_type, dialog_content, ai_response)
            VALUES (?, ?, ?, ?)
        ''', (user_id, dialog_type, dialog_content, ai_response))
        self.connection.commit()
        return cursor.lastrowid
    
    def get_user_by_username(self, username):
        """通过用户名获取用户"""
        cursor = self.connection.cursor()
        cursor.execute('SELECT * FROM users WHERE username = ?', (username,))
        row = cursor.fetchone()
        return row
    
    def get_words_by_category(self, category):
        """通过分类获取单词"""
        cursor = self.connection.cursor()
        cursor.execute('SELECT * FROM words WHERE category = ?', (category,))
        rows = cursor.fetchall()
        return rows
    
    def get_daily_words(self, count=10):
        """获取每日单词"""
        cursor = self.connection.cursor()
        cursor.execute('SELECT * FROM words ORDER BY RANDOM() LIMIT ?', (count,))
        rows = cursor.fetchall()
        return rows
    
    def get_dialog_history(self, user_id, limit=50):
        """获取用户对话历史"""
        cursor = self.connection.cursor()
        cursor.execute(
            '''SELECT dialog_type, dialog_content, ai_response, emotion_detected, created_at 
               FROM dialog_history 
               WHERE user_id = ? 
               ORDER BY created_at DESC 
               LIMIT ?'''
            , (user_id, limit)
        )
        rows = cursor.fetchall()
        return rows
    
    def get_dialog_stats(self):
        """获取对话统计"""
        cursor = self.connection.cursor()
        cursor.execute("SELECT COUNT(*) FROM dialog_history")
        total_count = cursor.fetchone()[0]
        
        cursor.execute("SELECT COUNT(*) FROM dialog_history WHERE emotion_detected = 'positive'")
        positive_count = cursor.fetchone()[0]
        
        cursor.execute("SELECT COUNT(*) FROM dialog_history WHERE emotion_detected = 'negative'")
        negative_count = cursor.fetchone()[0]
        
        cursor.execute("SELECT COUNT(*) FROM dialog_history WHERE emotion_detected = 'neutral'")
        neutral_count = cursor.fetchone()[0]
        
        return {
            "total": total_count,
            "positive": positive_count,
            "negative": negative_count,
            "neutral": neutral_count
        }
    
    def close(self):
        """关闭数据库连接"""
        self.connection.close()

# 初始化数据库和导入单词数据
def init_simple_db():
    db = SimpleDatabase()
    
    # 插入一些测试单词
    words = [
        {
            'word': 'apple',
            'pronunciation': 'ˈæpl',
            'meaning': '苹果',
            'example_sentence': 'I ate an apple for breakfast.',
            'difficulty_level': 1,
            'category': '日常生活'
        },
        {
            'word': 'book',
            'pronunciation': 'bʊk',
            'meaning': '书',
            'example_sentence': 'I read a book every night.',
            'difficulty_level': 1,
            'category': '日常生活'
        },
        {
            'word': 'computer',
            'pronunciation': 'kəmˈpjuːtər',
            'meaning': '计算机',
            'example_sentence': 'I use a computer for work.',
            'difficulty_level': 1,
            'category': '日常生活'
        },
        {
            'word': 'collaborate',
            'pronunciation': 'kəˈlæbəreɪt',
            'meaning': '合作',
            'example_sentence': 'We need to collaborate to finish the project.',
            'difficulty_level': 2,
            'category': '商务英语'
        },
        {
            'word': 'professional',
            'pronunciation': 'prəˈfɛʃənəl',
            'meaning': '专业的',
            'example_sentence': 'He is a professional musician.',
            'difficulty_level': 2,
            'category': '商务英语'
        },
        {
            'word': 'communication',
            'pronunciation': 'kəmˌjuːnɪˈkeɪʃən',
            'meaning': '沟通',
            'example_sentence': 'Good communication is essential in business.',
            'difficulty_level': 2,
            'category': '商务英语'
        },
        {
            'word': 'paradigm',
            'pronunciation': 'ˈpærədaɪm',
            'meaning': '范式',
            'example_sentence': 'This discovery represents a paradigm shift.',
            'difficulty_level': 3,
            'category': '学术英语'
        },
        {
            'word': 'conceptualize',
            'pronunciation': 'kənˈsepʃʊəlaɪz',
            'meaning': '概念化',
            'example_sentence': 'It\'s difficult to conceptualize such a complex idea.',
            'difficulty_level': 3,
            'category': '学术英语'
        },
        {
            'word': 'hypothesis',
            'pronunciation': 'haɪˈpɒθəsis',
            'meaning': '假设',
            'example_sentence': 'We need to test this hypothesis.',
            'difficulty_level': 3,
            'category': '学术英语'
        },
        {
            'word': 'happiness',
            'pronunciation': 'ˈhæpɪnəs',
            'meaning': '快乐',
            'example_sentence': 'Finding happiness is important.',
            'difficulty_level': 1,
            'category': '情感词汇'
        },
        {
            'word': 'confidence',
            'pronunciation': 'ˈkɒnfɪdəns',
            'meaning': '自信',
            'example_sentence': 'She has confidence in her abilities.',
            'difficulty_level': 2,
            'category': '情感词汇'
        },
        {
            'word': 'motivation',
            'pronunciation': 'ˌməʊtɪˈveɪʃən',
            'meaning': '动机',
            'example_sentence': 'Learning motivation is important for success.',
            'difficulty_level': 2,
            'category': '情感词汇'
        },
        {
            'word': 'friendship',
            'pronunciation': 'ˈfrɛndʃɪp',
            'meaning': '友谊',
            'example_sentence': 'True friendship lasts forever.',
            'difficulty_level': 2,
            'category': '文化词汇'
        },
        {
            'word': 'culture',
            'pronunciation': 'ˈkʌltʃər',
            'meaning': '文化',
            'example_sentence': 'Learning about different cultures is interesting.',
            'difficulty_level': 2,
            'category': '文化词汇'
        },
        {
            'word': 'technology',
            'pronunciation': 'tɛkˈnɒlədʒɪ',
            'meaning': '技术',
            'example_sentence': 'Technology changes our lives.',
            'difficulty_level': 2,
            'category': '专业术语'
        }
    ]
    
    for word in words:
        db.insert_word(word)
    
    # 插入测试用户
    db.insert_user('test_user_1', 'test1@example.com', 'test_hash_1')
    db.insert_user('test_user_2', 'test2@example.com', 'test_hash_2')
    db.insert_user('test_user_3', 'test3@example.com', 'test_hash_3')
    
    print("Database initialized with basic words and users")
    db.close()