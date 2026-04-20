#!/usr/bin/env python3
"""
数据库初始化脚本
"""

import sqlite3
import os

# 数据库路径
DB_PATH = 'database.sqlite'

# 初始化数据库
def init_database():
    # 删除现有数据库文件
    if os.path.exists(DB_PATH):
        os.remove(DB_PATH)
    
    # 创建数据库连接
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    # 创建表格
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
    
    # 插入测试单词数据
    words = [
        ('apple', 'ˈæpl', '苹果', 'I ate an apple for breakfast.', 1, '日常生活'),
        ('book', 'bʊk', '书', 'I read a book every night.', 1, '日常生活'),
        ('computer', 'kəmˈpjuːtər', '计算机', 'I use a computer for work.', 1, '日常生活'),
        ('collaborate', 'kəˈlæbəreɪt', '合作', 'We need to collaborate to finish the project.', 2, '商务英语'),
        ('professional', 'prəˈfɛʃənəl', '专业的', 'He is a professional musician.', 2, '商务英语'),
        ('communication', 'kəmˌjuːnɪˈkeɪʃən', '沟通', 'Good communication is essential in business.', 2, '商务英语'),
        ('paradigm', 'ˈpærədaɪm', '范式', 'This discovery represents a paradigm shift.', 3, '学术英语'),
        ('conceptualize', 'kənˈsepʃʊəlaɪz', '概念化', 'It\'s difficult to conceptualize such a complex idea.', 3, '学术英语'),
        ('hypothesis', 'haɪˈpɒθəsis', '假设', 'We need to test this hypothesis.', 3, '学术英语'),
        ('happiness', 'ˈhæpɪnəs', '快乐', 'Finding happiness is important.', 1, '情感词汇'),
        ('confidence', 'ˈkɒnfɪdəns', '自信', 'She has confidence in her abilities.', 2, '情感词汇'),
        ('motivation', 'ˌməʊtɪˈveɪʃən', '动机', 'Learning motivation is important for success.', 2, '情感词汇'),
        ('friendship', 'ˈfrɛndʃɪp', '友谊', 'True friendship lasts forever.', 2, '文化词汇'),
        ('culture', 'ˈkʌltʃər', '文化', 'Learning about different cultures is interesting.', 2, '文化词汇'),
        ('technology', 'tɛkˈnɒlədʒɪ', '技术', 'Technology changes our lives.', 2, '专业术语')
    ]
    
    cursor.executemany('''
        INSERT INTO words (word, pronunciation, meaning, example_sentence, difficulty_level, category)
        VALUES (?, ?, ?, ?, ?, ?)
    ''', words)
    
    # 插入测试用户
    cursor.execute('''
        INSERT INTO users (username, email, password_hash)
        VALUES ('test_user_1', 'test1@example.com', 'test_hash_1')
    ''')
    
    cursor.execute('''
        INSERT INTO users (username, email, password_hash)
        VALUES ('test_user_2', 'test2@example.com', 'test_hash_2')
    ''')
    
    cursor.execute('''
        INSERT INTO users (username, email, password_hash)
        VALUES ('test_user_3', 'test3@example.com', 'test_hash_3')
    ''')
    
    conn.commit()
    
    # 统计数据
    cursor.execute('SELECT COUNT(*) FROM users')
    user_count = cursor.fetchone()[0]
    
    cursor.execute('SELECT COUNT(*) FROM words')
    word_count = cursor.fetchone()[0]
    
    conn.close()
    
    print(f"Database initialized successfully!")
    print(f"Users: {user_count}, Words: {word_count}")
    print(f"Database file: {DB_PATH}")
    
    return True

if __name__ == "__main__":
    try:
        init_database()
    except Exception as e:
        print(f"Database initialization failed: {e}")