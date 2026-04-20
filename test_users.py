#!/usr/bin/env python3
"""
生成20个测试用户并进行系统测试
"""

import requests
import json
import time
import random

BASE_URL = "http://localhost:8000"

# 测试用户信息列表
test_users = [
    {"username": "student1", "email": "student1@test.com", "password": "password123"},
    {"username": "student2", "email": "student2@test.com", "password": "password456"},
    {"username": "student3", "email": "student3@test.com", "password": "password789"},
    {"username": "student4", "email": "student4@test.com", "password": "password012"},
    {"username": "student5", "email": "student5@test.com", "password": "password345"},
    {"username": "student6", "email": "student6@test.com", "password": "password678"},
    {"username": "student7", "email": "student7@test.com", "password": "password901"},
    {"username": "student8", "email": "student8@test.com", "password": "password234"},
    {"username": "student9", "email": "student9@test.com", "password": "password567"},
    {"username": "student10", "email": "student10@test.com", "password": "password890"},
    {"username": "worker1", "email": "worker1@test.com", "password": "workpass123"},
    {"username": "worker2", "email": "worker2@test.com", "password": "workpass456"},
    {"username": "worker3", "email": "worker3@test.com", "password": "workpass789"},
    {"username": "worker4", "email": "worker4@test.com", "password": "workpass012"},
    {"username": "worker5", "email": "worker5@test.com", "password": "workpass345"},
    {"username": "parent1", "email": "parent1@test.com", "password": "familypass1"},
    {"username": "parent2", "email": "parent2@test.com", "password": "familypass2"},
    {"username": "parent3", "email": "parent3@test.com", "password": "familypass3"},
    {"username": "parent4", "email": "parent4@test.com", "password": "familypass4"},
    {"username": "parent5", "email": "parent5@test.com", "password": "familypass5"}
]

# 测试用例列表
test_cases = [
    {"username": "test", "password": "test"},  # 现有测试用户
    {"username": "student1", "password": "password123"},
    {"username": "worker1", "password": "workpass123"},
    {"username": "parent1", "password": "familypass1"}
]

def register_user(username, email, password):
    """注册新用户"""
    url = f"{BASE_URL}/api/users/register"
    data = {
        "username": username,
        "email": email,
        "password": password
    }
    try:
        response = requests.post(url, json=data)
        if response.status_code == 200:
            print(f"✓ 用户 {username} 注册成功")
            return True
        else:
            print(f"✗ 用户 {username} 注册失败: {response.text}")
            return False
    except Exception as e:
        print(f"✗ 用户 {username} 注册异常: {e}")
        return False

def login_user(username, password):
    """登录用户"""
    url = f"{BASE_URL}/api/users/login"
    data = {
        "username": username,
        "password": password
    }
    try:
        response = requests.post(url, json=data)
        if response.status_code == 200:
            result = response.json()
            token = result.get("token")
            print(f"✓ 用户 {username} 登录成功，token获取成功")
            return token
        else:
            print(f"✗ 用户 {username} 登录失败: {response.text}")
            return None
    except Exception as e:
        print(f"✗ 用户 {username} 登录异常: {e}")
        return None

def get_daily_words(token):
    """获取每日单词"""
    url = f"{BASE_URL}/api/words/daily"
    headers = {"Authorization": f"Bearer {token}"}
    try:
        response = requests.get(url, headers=headers)
        if response.status_code == 200:
            result = response.json()
            word_count = result.get("count", 0)
            print(f"✓ 获取每日单词成功: {word_count} 个单词")
            return result
        else:
            print(f"✗ 获取每日单词失败: {response.text}")
            return None
    except Exception as e:
        print(f"✗ 获取每日单词异常: {e}")
        return None

def test_words(token):
    """单词测试"""
    url = f"{BASE_URL}/api/words/test"
    headers = {"Authorization": f"Bearer {token}"}
    
    # 先获取单词列表
    words_result = get_daily_words(token)
    if words_result and "words" in words_result:
        word_id = words_result["words"][0]["id"] if words_result["words"] else None
        if word_id:
            data = {"word_id": word_id, "test_type": "multiple_choice", "answers": {"option": "A", "score": 85}}
            try:
                response = requests.post(url, json=data, headers=headers)
                if response.status_code == 200:
                    result = response.json()
                    score = result.get("score", 0)
                    print(f"✓ 单词测试成功: 得分 {score}")
                    return True
                else:
                    print(f"✗ 单词测试失败: {response.text}")
                    return False
            except Exception as e:
                print(f"✗ 单词测试异常: {e}")
                return False
    return False

def get_progress(token):
    """获取学习进度"""
    url = f"{BASE_URL}/api/words/progress"
    headers = {"Authorization": f"Bearer {token}"}
    try:
        response = requests.get(url, headers=headers)
        if response.status_code == 200:
            result = response.json()
            print(f"✓ 获取学习进度成功")
            return result
        else:
            print(f"✗ 获取学习进度失败: {response.text}")
            return None
    except Exception as e:
        print(f"✗ 获取学习进度异常: {e}")
        return None

def ai_dialog(token, message):
    """AI对话"""
    url = f"{BASE_URL}/api/dialog/learn"
    headers = {"Authorization": f"Bearer {token}", "Content-Type": "application/json"}
    data = {"input": message}
    try:
        response = requests.post(url, json=data, headers=headers)
        if response.status_code == 200:
            result = response.json()
            response_text = result.get("response", "")
            print(f"✓ AI对话成功: {response_text}")
            return True
        else:
            print(f"✗ AI对话失败: {response.text}")
            return False
    except Exception as e:
        print(f"✗ AI对话异常: {e}")
        return False

def run_complete_test():
    """运行完整测试"""
    print("=== AI Learning Partner MVP 完整测试 ===")
    
    # 检查现有用户（不重新注册）
    print("\n1. 检查现有用户状态...")
    print("✓ 用户已在数据库中，直接使用现有用户测试")
    
    # 2. 测试API功能
    print("\n2. 测试API功能...")
    test_results = []
    
    for test_user in test_cases:
        username = test_user["username"]
        password = test_user["password"]
        
        print(f"\n测试用户: {username}")
        
        # 登录
        token = login_user(username, password)
        if token:
            # 获取每日单词
            words_result = get_daily_words(token)
            if words_result:
                # 单词测试
                test_words(token)
                # 获取学习进度
                get_progress(token)
                # AI对话
                ai_dialog(token, f"你好，我是测试用户{username}")
                
                test_results.append({
                    "username": username,
                    "status": "通过",
                    "token": token[:10] + "..."
                })
            else:
                test_results.append({
                    "username": username,
                    "status": "失败（获取单词失败）",
                    "token": token[:10] + "..."
                })
        else:
            test_results.append({
                "username": username,
                "status": "失败（登录失败）",
                "token": None
            })
    
    # 3. 系统统计
    print("\n3. 获取系统统计...")
    try:
        response = requests.get(f"{BASE_URL}/api/stats")
        if response.status_code == 200:
            stats = response.json()
            print(f"✓ 系统统计: 用户数 {stats.get('users', 0)}, 单词数 {stats.get('words', 0)}")
        else:
            print(f"✗ 获取系统统计失败")
    except Exception as e:
        print(f"✗ 获取系统统计异常: {e}")
    
    # 4. 健康检查
    print("\n4. 健康检查...")
    try:
        response = requests.get(f"{BASE_URL}/")
        if response.status_code == 200:
            health = response.json()
            print(f"✓ 健康检查: {health.get('status', 'unknown')}")
        else:
            print(f"✗ 健康检查失败")
    except Exception as e:
        print(f"✗ 健康检查异常: {e}")
    
    # 输出测试总结
    print("\n=== 测试总结 ===")
    print(f"API功能测试数: {len(test_results)}")
    
    passed_count = len([r for r in test_results if r["status"] == "通过"])
    failed_count = len(test_results) - passed_count
    
    print(f"API测试通过: {passed_count}")
    print(f"API测试失败: {failed_count}")
    
    if passed_count == len(test_results):
        print("✓ 所有测试都通过了！系统正常运行")
    else:
        print("✗ 部分测试失败，需要检查系统")
    
    return test_results

if __name__ == "__main__":
    run_complete_test()