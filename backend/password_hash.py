"""
密码哈希工具 - 使用SHA256 + salt
"""

import hashlib
import secrets

def hash_password(password: str) -> str:
    """哈希密码：生成随机salt并使用SHA256"""
    salt = secrets.token_hex(16)
    pwd_hash = hashlib.sha256((password + salt).encode()).hexdigest()
    return f"{salt}${pwd_hash}"

def verify_password(password: str, stored: str) -> bool:
    """验证密码"""
    try:
        salt, pwd_hash = stored.split('$')
        return hashlib.sha256((password + salt).encode()).hexdigest() == pwd_hash
    except:
        # 兼容旧密码（明文）
        return password == stored

def migrate_password(password: str) -> str:
    """密码迁移：如果密码没有salt则哈希"""
    if '$' not in str(password):
        return hash_password(password)
    return password

# 测试
if __name__ == "__main__":
    test_pwd = "test123"
    hashed = hash_password(test_pwd)
    print(f"原始: {test_pwd}")
    print(f"哈希: {hashed}")
    print(f"验证: {verify_password(test_pwd, hashed)}")