"""
单词数据导入脚本
"""

import sys
sys.path.append('../backend')

from models import Word, get_session, close_session
import csv
import os

# 基础单词数据
basic_words = [
    {
        "word": "apple",
        "pronunciation": "ˈæpl",
        "meaning": "苹果",
        "example_sentence": "I ate an apple for breakfast.",
        "difficulty_level": 1,
        "category": "日常生活"
    },
    {
        "word": "book",
        "pronunciation": "bʊk",
        "meaning": "书",
        "example_sentence": "I read a book every night.",
        "difficulty_level": 1,
        "category": "日常生活"
    },
    {
        "word": "computer",
        "pronunciation": "kəmˈpjuːtər",
        "meaning": "计算机",
        "example_sentence": "I use a computer for work.",
        "difficulty_level": 1,
        "category": "日常生活"
    },
    {
        "word": "collaborate",
        "pronunciation": "kəˈlæbəreɪt",
        "meaning": "合作",
        "example_sentence": "We need to collaborate to finish the project.",
        "difficulty_level": 2,
        "category": "商务英语"
    },
    {
        "word": "professional",
        "pronunciation": "prəˈfɛʃənəl",
        "meaning": "专业的",
        "example_sentence": "He is a professional musician.",
        "difficulty_level": 2,
        "category": "商务英语"
    },
    {
        "word": "communication",
        "pronunciation": "kəmˌjuːnɪˈkeɪʃən",
        "meaning": "沟通",
        "example_sentence": "Good communication is essential in business.",
        "difficulty_level": 2,
        "category": "商务英语"
    },
    {
        "word": "paradigm",
        "pronunciation": "ˈpærədaɪm",
        "meaning": "范式",
        "example_sentence": "This discovery represents a paradigm shift.",
        "difficulty_level": 3,
        "category": "学术英语"
    },
    {
        "word": "conceptualize",
        "pronunciation": "kənˈsepʃʊəlaɪz",
        "meaning": "概念化",
        "example_sentence": "It's difficult to conceptualize such a complex idea.",
        "difficulty_level": 3,
        "category": "学术英语"
    },
    {
        "word": "hypothesis",
        "pronunciation": "haɪˈpɒθəsis",
        "meaning": "假设",
        "example_sentence": "We need to test this hypothesis.",
        "difficulty_level": 3,
        "category": "学术英语"
    },
    {
        "word": "happiness",
        "pronunciation": "ˈhæpɪnəs",
        "meaning": "快乐",
        "example_sentence": "Finding happiness is important.",
        "difficulty_level": 1,
        "category": "情感词汇"
    },
    {
        "word": "confidence",
        "pronunciation": "ˈkɒnfɪdəns",
        "meaning": "自信",
        "example_sentence": "She has confidence in her abilities.",
        "difficulty_level": 2,
        "category": "情感词汇"
    },
    {
        "word": "motivation",
        "pronunciation": "ˌməʊtɪˈveɪʃən",
        "meaning": "动机",
        "example_sentence": "Learning motivation is important for success.",
        "difficulty_level": 2,
        "category": "情感词汇"
    },
    {
        "word": "friendship",
        "pronunciation": "ˈfrɛndʃɪp",
        "meaning": "友谊",
        "example_sentence": "True friendship lasts forever.",
        "difficulty_level": 2,
        "category": "文化词汇"
    },
    {
        "word": "culture",
        "pronunciation": "ˈkʌltʃər",
        "meaning": "文化",
        "example_sentence": "Learning about different cultures is interesting.",
        "difficulty_level": 2,
        "category": "文化词汇"
    },
    {
        "word": "technology",
        "pronunciation": "tɛkˈnɒlədʒɪ",
        "meaning": "技术",
        "example_sentence": "Technology changes our lives.",
        "difficulty_level": 2,
        "category": "专业术语"
    }
]

def seed_words():
    """导入单词数据"""
    session = get_session()
    
    # 清空现有单词
    session.query(Word).delete()
    
    # 导入单词数据
    for word_data in basic_words:
        word = Word(**word_data)
        session.add(word)
    
    # 提交更改
    session.commit()
    
    # 统计单词数量
    word_count = session.query(Word).count()
    
    close_session(session)
    
    print(f"Seeded {word_count} words successfully!")
    return word_count

if __name__ == "__main__":
    try:
        count = seed_words()
        print(f"Total words seeded: {count}")
    except Exception as e:
        print(f"Word seeding failed: {e}")