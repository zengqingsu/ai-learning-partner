"""
创建测试用户脚本
"""

import sys
sys.path.append('../backend')

from models import User, get_session, close_session
from datetime import datetime

def create_test_users():
    """创建测试用户"""
    session = get_session()
    
    # 创建测试用户
    test_users = [
        {
            "username": "test_user_1",
            "email": "test1@example.com",
            "password_hash": "test_hash_1",
            "learning_style": "visual",
            "daily_target": 10
        },
        {
            "username": "test_user_2",
            "email": "test2@example.com",
            "password_hash": "test_hash_2",
            "learning_style": "auditory",
            "daily_target": 15
        },
        {
            "username": "test_user_3",
            "email": "test3@example.com",
            "password_hash": "test_hash_3",
            "learning_style": "logical",
            "daily_target": 20
        }
    ]
    
    for user_data in test_users:
        user = User(**user_data)
        session.add(user)
    
    session.commit()
    
    user_count = session.query(User).count()
    
    close_session(session)
    
    print(f"Created {user_count} test users successfully!")
    return user_count

if __name__ == "__main__":
    try:
        count = create_test_users()
        print(f"Total users created: {count}")
    except Exception as e:
        print(f"User creation failed: {e}")