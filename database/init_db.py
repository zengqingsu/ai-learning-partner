"""
数据库初始化脚本
"""

import sys
sys.path.append('../backend')

from models import create_tables, init_db

# 初始化数据库
if __name__ == "__main__":
    try:
        init_db()
        print("Database initialization completed successfully!")
    except Exception as e:
        print(f"Database initialization failed: {e}")