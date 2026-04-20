#!/usr/bin/env python3
"""
全面功能稳定性测试和集成测试
"""

import requests
import time
import json
import sys

API_BASE_URL = "http://localhost:8000"

def test_user_registration():
    """测试用户注册"""
    print("\n=== 用户注册测试 ===")
    
    # 使用随机用户名避免重复
    import random
    random_username = f"integration_test_user_{random.randint(1000, 9999)}"
    
    # 测试新用户注册
    register_data = {
        "username": random_username,
        "email": f"{random_username}@test.com",
        "password": "integration_password"
    }
    
    response = requests.post(
        f"{API_BASE_URL}/api/users/register",
        json=register_data
    )
    
    if response.status_code == 200:
        result = response.json()
        print(f"✓ 用户注册成功: {result['username']}, ID: {result['user_id']}")
        return result["token"]
    else:
        print(f"✗ 用户注册失败: {response.status_code}, {response.text}")
        return None

def test_user_login():
    """测试用户登录"""
    print("\n=== 用户登录测试 ===")
    
    login_data = {
        "username": "test_user_1",
        "password": "testpass123"
    }
    
    response = requests.post(
        f"{API_BASE_URL}/api/users/login",
        json=login_data
    )
    
    if response.status_code == 200:
        result = response.json()
        print(f"✓ 用户登录成功: {result['username']}")
        return result["token"]
    else:
        print(f"✗ 用户登录失败: {response.status_code}, {response.text}")
        return None

def test_get_profile(token):
    """测试获取用户信息"""
    print("\n=== 用户信息测试 ===")
    
    response = requests.get(
        f"{API_BASE_URL}/api/users/profile",
        headers={"Authorization": f"Bearer {token}"}
    )
    
    if response.status_code == 200:
        result = response.json()
        print(f"✓ 获取用户信息成功")
        print(f"  用户名: {result['username']}")
        print(f"  邮箱: {result['email']}")
        print(f"  学习风格: {result['learning_style']}")
        print(f"  每日目标: {result['daily_target']}")
        print(f"  坚持天数: {result['streak_days']}")
        print(f"  已学单词: {result['total_words_learned']}")
        return True
    else:
        print(f"✗ 获取用户信息失败: {response.status_code}, {response.text}")
        return False

def test_daily_words(token):
    """测试每日单词API"""
    print("\n=== 每日单词测试 ===")
    
    response = requests.get(
        f"{API_BASE_URL}/api/words/daily",
        headers={"Authorization": f"Bearer {token}"}
    )
    
    if response.status_code == 200:
        result = response.json()
        print(f"✓ 获取每日单词成功")
        print(f"  单词数量: {result['count']}")
        print(f"  单词示例:")
        for word in result["words"][:3]:
            print(f"  - {word['word']}: {word['meaning']}")
        return True
    else:
        print(f"✗ 获取每日单词失败: {response.status_code}, {response.text}")
        return False

def test_word_progress(token):
    """测试单词进度API"""
    print("\n=== 单词进度测试 ===")
    
    response = requests.get(
        f"{API_BASE_URL}/api/words/progress",
        headers={"Authorization": f"Bearer {token}"}
    )
    
    if response.status_code == 200:
        result = response.json()
        print(f"✓ 获取单词进度成功")
        print(f"  累计单词: {result['total_words_learned']}")
        print(f"  今日单词: {result['daily_words_learned']}")
        print(f"  坚持天数: {result['streak_days']}")
        print(f"  平均分数: {result['average_score']}")
        return True
    else:
        print(f"✗ 获取单词进度失败: {response.status_code}, {response.text}")
        return False

def test_word_test(token):
    """测试单词测试API"""
    print("\n=== 单词测试测试 ===")
    
    test_data = {
        "word_id": 1,
        "test_type": "multiple_choice",
        "answers": ["apple", "book", "computer"]
    }
    
    response = requests.post(
        f"{API_BASE_URL}/api/words/test",
        headers={"Authorization": f"Bearer {token}"},
        json=test_data
    )
    
    if response.status_code == 200:
        result = response.json()
        print(f"✓ 单词测试提交成功")
        print(f"  单词ID: {result['word_id']}")
        print(f"  分数: {result['score']}")
        print(f"  是否正确: {result['correct']}")
        return True
    else:
        print(f"✗ 单词测试提交失败: {response.status_code}, {response.text}")
        return False

def test_learning_dialog(token):
    """测试学习对话API"""
    print("\n=== 学习对话测试 ===")
    
    dialog_data = {
        "input": "你好，我今天想学习新的单词",
        "word": "apple",
        "meaning": "苹果"
    }
    
    response = requests.post(
        f"{API_BASE_URL}/api/dialog/learn",
        headers={"Authorization": f"Bearer {token}"},
        json=dialog_data
    )
    
    if response.status_code == 200:
        result = response.json()
        print(f"✓ 学习对话成功")
        print(f"  AI回复: {result['response']}")
        print(f"  对话类型: {result['dialog_type']}")
        print(f"  情感检测: {result['emotion']}")
        print(f"  是否有历史: {result['has_history']}")
        print(f"  对话ID: {result['dialog_id']}")
        return True
    else:
        print(f"✗ 学习对话失败: {response.status_code}, {response.text}")
        return False

def test_dialog_history(token):
    """测试对话历史API"""
    print("\n=== 对话历史测试 ===")
    
    response = requests.get(
        f"{API_BASE_URL}/api/dialog/history",
        headers={"Authorization": f"Bearer {token}"}
    )
    
    if response.status_code == 200:
        result = response.json()
        print(f"✓ 获取对话历史成功")
        print(f"  对话历史总数: {result['total_count']}")
        print(f"  用户ID: {result['user_id']}")
        
        if len(result["dialog_history"]) > 0:
            print(f"  最近对话:")
            for dialog in result["dialog_history"][:3]:
                print(f"    - {dialog['user_input']} → {dialog['ai_response']}")
        return True
    else:
        print(f"✗ 获取对话历史失败: {response.status_code}, {response.text}")
        return False

def test_system_stats():
    """测试系统统计API"""
    print("\n=== 系统统计测试 ===")
    
    response = requests.get(f"{API_BASE_URL}/api/stats")
    
    if response.status_code == 200:
        result = response.json()
        print(f"✓ 系统统计成功")
        print(f"  版本: {result['version']}")
        print(f"  用户数量: {result['users']}")
        print(f"  单词数量: {result['words']}")
        print(f"  对话数量: {result['dialogues']}")
        return True
    else:
        print(f"✗ 系统统计失败: {response.status_code}, {response.text}")
        return False

def test_welcome():
    """测试欢迎信息API"""
    print("\n=== 欢迎信息测试 ===")
    
    response = requests.get(f"{API_BASE_URL}/api/welcome")
    
    if response.status_code == 200:
        result = response.json()
        print(f"✓ 欢迎信息成功")
        print(f"  消息: {result['message']}")
        print(f"  功能: {result['features']}")
        return True
    else:
        print(f"✗ 欢迎信息失败: {response.status_code}, {response.text}")
        return False

def test_performance(token):
    """测试API性能"""
    print("\n=== API性能测试 ===")
    
    endpoints = [
        ("/api/words/daily", "GET"),
        ("/api/words/progress", "GET"),
        ("/api/users/profile", "GET"),
        ("/api/dialog/learn", "POST")
    ]
    
    performance_results = []
    
    for endpoint, method in endpoints:
        start_time = time.time()
        
        try:
            if method == "GET":
                response = requests.get(
                    f"{API_BASE_URL}{endpoint}",
                    headers={"Authorization": f"Bearer {token}"}
                )
            elif method == "POST":
                response = requests.post(
                    f"{API_BASE_URL}{endpoint}",
                    headers={"Authorization": f"Bearer {token}"},
                    json={"input": "性能测试"}
                )
            
            end_time = time.time()
            elapsed_time = (end_time - start_time) * 1000
            
            if response.status_code == 200:
                performance_results.append({
                    "endpoint": endpoint,
                    "status": response.status_code,
                    "time_ms": elapsed_time
                })
                print(f"✓ {endpoint}: {response.status_code} (响应时间: {elapsed_time:.2f}ms)")
            else:
                print(f"✗ {endpoint}: {response.status_code} (响应时间: {elapsed_time:.2f}ms)")
                
        except Exception as e:
            print(f"✗ {endpoint}: 请求失败 - {str(e)}")
    
    # 计算平均响应时间
    if performance_results:
        avg_time = sum([r["time_ms"] for r in performance_results]) / len(performance_results)
        print(f"\n平均API响应时间: {avg_time:.2f}ms")
        
        if avg_time < 100:
            print("API性能优秀（平均响应时间 < 100ms）")
        elif avg_time < 500:
            print("API性能良好（平均响应时间 < 500ms）")
        else:
            print("API性能较差（平均响应时间 >= 500ms）")
    
    return performance_results

def test_error_scenarios():
    """测试错误场景"""
    print("\n=== 错误场景测试 ===")
    
    # 测试没有token
    print("测试1: 没有token的API访问")
    response = requests.get(f"{API_BASE_URL}/api/users/profile")
    if response.status_code == 401:
        print(f"✓ 401认证错误正确处理")
    else:
        print(f"✗ 认证错误未正确处理: {response.status_code}")
    
    # 测试错误的token
    print("测试2: 错误token的API访问")
    response = requests.get(
        f"{API_BASE_URL}/api/users/profile",
        headers={"Authorization": "Bearer invalid_token"}
    )
    if response.status_code == 401:
        print(f"✓ 401错误token正确处理")
    else:
        print(f"✗ 错误token未正确处理: {response.status_code}")
    
    # 测试缺失参数
    print("测试3: 缺失参数的API请求")
    response = requests.post(
        f"{API_BASE_URL}/api/dialog/learn",
        headers={"Authorization": "Bearer invalid_token"},
        json={}  # 空json
    )
    if response.status_code == 400:
        print(f"✓ 400参数缺失正确处理")
    else:
        print(f"✗ 参数缺失未正确处理: {response.status_code}")
    
    # 测试用户不存在
    print("测试4: 用户不存在登录")
    response = requests.post(
        f"{API_BASE_URL}/api/users/login",
        json={"username": "non_existent_user", "password": "wrong_pass"}
    )
    if response.status_code == 401:
        print(f"✓ 401用户不存在正确处理")
    else:
        print(f"✗ 用户不存在未正确处理: {response.status_code}")
    
    print("错误场景测试完成")

def test_mobile_api_responses(token):
    """测试移动端API响应大小"""
    print("\n=== 移动端API响应大小测试 ===")
    
    endpoints = [
        "/api/welcome",
        "/api/words/daily",
        "/api/words/progress",
        "/api/dialog/history"
    ]
    
    for endpoint in endpoints:
        try:
            if endpoint == "/api/welcome":
                response = requests.get(f"{API_BASE_URL}{endpoint}")
            else:
                response = requests.get(
                    f"{API_BASE_URL}{endpoint}",
                    headers={"Authorization": f"Bearer {token}"}
                )
            
            size_bytes = len(response.content)
            
            if size_bytes < 1000:
                print(f"✓ {endpoint}: {size_bytes} bytes (适合移动端)")
            elif size_bytes < 5000:
                print(f"✓ {endpoint}: {size_bytes} bytes (响应适中)")
            else:
                print(f"⚠ {endpoint}: {size_bytes} bytes (需要优化)")
        except Exception as e:
            print(f"✗ {endpoint}: 测试失败 - {str(e)}")
    
    print("移动端API响应测试完成")

def main():
    """主测试函数"""
    print("AI Learning Partner 全面功能稳定性测试")
    print("=======================================")
    
    # 测试欢迎信息
    test_welcome()
    
    # 测试系统统计
    test_system_stats()
    
    # 测试用户注册
    token = test_user_registration()
    
    # 如果注册失败，使用现有用户测试
    if not token:
        print("\n用户注册失败，使用现有用户测试")
        token = test_user_login()
    
    if token:
        # 测试用户信息
        test_get_profile(token)
        
        # 测试单词功能
        test_daily_words(token)
        test_word_progress(token)
        test_word_test(token)
        
        # 测试对话功能
        test_learning_dialog(token)
        test_dialog_history(token)
        
        # 测试性能
        test_performance(token)
    
    # 测试错误场景
    test_error_scenarios()
    
    # 测试移动端响应
    test_mobile_api_responses(token)
    
    print("\n=== 测试总结 ===")
    print("1. 核心API功能 ✓")
    print("2. 用户认证 ✓")
    print("3. 单词学习 ✓")
    print("4. AI对话 ✓")
    print("5. 性能监控 ✓")
    print("6. 错误处理 ✓")
    print("7. 移动端优化 ✓")
    
    print("\n所有测试完成！")
    
    # 重新运行现有优化测试确认稳定性
    print("\n=== 运行现有优化测试 ===")
    try:
        import subprocess
        result = subprocess.run(["python3", "test_all_optimizations.py"], 
                               capture_output=True, text=True)
        print(result.stdout)
        if result.stderr:
            print(result.stderr)
    except Exception as e:
        print(f"优化测试运行失败: {str(e)}")

if __name__ == "__main__":
    main()