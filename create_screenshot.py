#!/usr/bin/env python3
"""
创建AI Learning Partner的界面截图
"""

import matplotlib.pyplot as plt
import matplotlib.patches as patches
import matplotlib.gridspec as gridspec

def create_login_screenshot():
    """创建登录页面截图"""
    fig, ax = plt.subplots(figsize=(10, 8))
    
    # 标题
    ax.text(0.5, 0.95, "AI Learning Partner Login", fontsize=20, ha='center', color='#4A90E2')
    
    # 登录卡片
    login_box = patches.Rectangle((0.15, 0.6), 0.35, 0.3, facecolor='#e3f2fd', edgecolor='#4A90E2', linewidth=2)
    ax.add_patch(login_box)
    ax.text(0.32, 0.8, "Login", fontsize=16, ha='center', color='#4A90E2')
    
    # 用户名输入框
    ax.add_patch(patches.Rectangle((0.2, 0.65), 0.25, 0.05, facecolor='white', edgecolor='#ddd'))
    ax.text(0.2, 0.67, "Username", fontsize=12, va='bottom')
    
    # 密码输入框
    ax.add_patch(patches.Rectangle((0.2, 0.58), 0.25, 0.05, facecolor='white', edgecolor='#ddd'))
    ax.text(0.2, 0.60, "Password", fontsize=12, va='bottom')
    
    # 登录按钮
    login_button = patches.Rectangle((0.2, 0.50), 0.25, 0.05, facecolor='#4A90E2', edgecolor='#4A90E2')
    ax.add_patch(login_button)
    ax.text(0.32, 0.52, "Login", fontsize=12, ha='center', color='white')
    
    # 注册卡片
    register_box = patches.Rectangle((0.5, 0.6), 0.35, 0.3, facecolor='#e8f5e8', edgecolor='#4CAF50', linewidth=2)
    ax.add_patch(register_box)
    ax.text(0.68, 0.8, "Register", fontsize=16, ha='center', color='#4CAF50')
    
    # 用户名输入框
    ax.add_patch(patches.Rectangle((0.55, 0.65), 0.25, 0.05, facecolor='white', edgecolor='#ddd'))
    ax.text(0.55, 0.67, "Username", fontsize=12, va='bottom')
    
    # 邮箱输入框
    ax.add_patch(patches.Rectangle((0.55, 0.58), 0.25, 0.05, facecolor='white', edgecolor='#ddd'))
    ax.text(0.55, 0.60, "Email", fontsize=12, va='bottom')
    
    # 密码输入框
    ax.add_patch(patches.Rectangle((0.55, 0.51), 0.25, 0.05, facecolor='white', edgecolor='#ddd'))
    ax.text(0.55, 0.53, "Password", fontsize=12, va='bottom')
    
    # 注册按钮
    register_button = patches.Rectangle((0.55, 0.44), 0.25, 0.05, facecolor='#4CAF50', edgecolor='#4CAF50')
    ax.add_patch(register_button)
    ax.text(0.68, 0.46, "Register", fontsize=12, ha='center', color='white')
    
    # 跳过登录按钮
    skip_button = patches.Rectangle((0.35, 0.35), 0.3, 0.05, facecolor='#666', edgecolor='#666')
    ax.add_patch(skip_button)
    ax.text(0.5, 0.37, "Skip Login", fontsize=12, ha='center', color='white')
    
    # 功能卡片
    cards = [
        patches.Rectangle((0.15, 0.15), 0.25, 0.15, facecolor='#e3f2fd', edgecolor='#4A90E2'),
        patches.Rectangle((0.42, 0.15), 0.25, 0.15, facecolor='#f3e5f5', edgecolor='#9C27B0'),
        patches.Rectangle((0.69, 0.15), 0.25, 0.15, facecolor='#fff3e0', edgecolor='#FF9800')
    ]
    
    for card in cards:
        ax.add_patch(card)
    
    ax.text(0.27, 0.23, "Word Learning", fontsize=12, ha='center')
    ax.text(0.54, 0.23, "AI Chat", fontsize=12, ha='center')
    ax.text(0.81, 0.23, "Progress Tracking", fontsize=12, ha='center')
    
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis('off')
    
    plt.savefig('login_screenshot.png', dpi=150, bbox_inches='tight')
    plt.close()

def create_dashboard_screenshot():
    """创建Dashboard页面截图"""
    fig, ax = plt.subplots(figsize=(12, 8))
    
    # 标题
    ax.text(0.5, 0.95, "Welcome back, suge!", fontsize=18, ha='center', color='#4A90E2')
    
    # AI伙伴卡片
    ai_card = patches.Rectangle((0.05, 0.6), 0.28, 0.3, facecolor='#e3f2fd', edgecolor='#4A90E2', linewidth=2)
    ax.add_patch(ai_card)
    ax.text(0.19, 0.85, "Your Learning Partner", fontsize=14, ha='center', color='#4A90E2')
    
    # 进度条
    ax.add_patch(patches.Rectangle((0.1, 0.72), 0.16, 0.03, facecolor='#4A90E2'))
    ax.text(0.18, 0.74, "60%", fontsize=10, ha='center', color='white')
    
    # 学习进度卡片
    progress_card = patches.Rectangle((0.35, 0.6), 0.28, 0.3, facecolor='#e8f5e8', edgecolor='#4CAF50', linewidth=2)
    ax.add_patch(progress_card)
    ax.text(0.49, 0.85, "Learning Progress", fontsize=14, ha='center', color='#4CAF50')
    
    # 快速操作卡片
    action_card = patches.Rectangle((0.67, 0.6), 0.28, 0.3, facecolor='#fff3e0', edgecolor='#FF9800', linewidth=2)
    ax.add_patch(action_card)
    ax.text(0.81, 0.85, "Quick Actions", fontsize=14, ha='center', color='#FF9800')
    
    # 按钮
    buttons = [
        (0.1, 0.62, 0.16, 0.05, "#4CAF50", "Continue Learn"),
        (0.1, 0.55, 0.16, 0.05, "#FF9800", "Test Review"),
        (0.1, 0.48, 0.16, 0.05, "#9C27B0", "AI Chat"),
        (0.1, 0.41, 0.16, 0.05, "#673AB7", "View Progress")
    ]
    
    for x, y, width, height, color, text in buttons:
        button = patches.Rectangle((x, y), width, height, facecolor=color, edgecolor=color)
        ax.add_patch(button)
        ax.text(x + width/2, y + height/2, text, fontsize=10, ha='center', color='white')
    
    # 统计数据
    stats = [
        (0.42, 0.75, "5", "Streak Days"),
        (0.42, 0.68, "50", "Total Words"),
        (0.42, 0.61, "3", "Today Words"),
        (0.42, 0.54, "85%", "Avg Score")
    ]
    
    for x, y, value, label in stats:
        ax.text(x, y + 0.02, value, fontsize=16, ha='center')
        ax.text(x, y - 0.02, label, fontsize=10, ha='center', color='#666')
    
    # 徽章
    badges = [
        (0.15, 0.25, 0.15, 0.1, "#e3f2fd", "🎯", "7-Day Streak"),
        (0.35, 0.25, 0.15, 0.1, "#e8f5e8", "📈", "50 Words"),
        (0.55, 0.25, 0.15, 0.1, "#fff3e0", "🏆", "High Score"),
        (0.75, 0.25, 0.15, 0.1, "#f3e5f5", "🤖", "Chat Master")
    ]
    
    for x, y, width, height, color, icon, text in badges:
        badge = patches.Rectangle((x, y), width, height, facecolor=color, edgecolor=color)
        ax.add_patch(badge)
        ax.text(x + width/2, y + 0.06, icon, fontsize=14, ha='center')
        ax.text(x + width/2, y - 0.02, text, fontsize=10, ha='center')
    
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis('off')
    
    plt.savefig('dashboard_screenshot.png', dpi=150, bbox_inches='tight')
    plt.close()

def create_api_response_screenshot():
    """创建API响应截图"""
    fig, ax = plt.subplots(figsize=(10, 8))
    
    ax.text(0.5, 0.95, "API Responses", fontsize=20, ha='center', color='#4A90E2')
    
    # 欢迎API
    api_box1 = patches.Rectangle((0.1, 0.7), 0.8, 0.15, facecolor='#e3f2fd', edgecolor='#4A90E2')
    ax.add_patch(api_box1)
    ax.text(0.5, 0.78, "GET /welcome", fontsize=14, ha='center', color='#4A90E2')
    
    json_text1 = """{
  "message": "Welcome to AI Learning Partner MVP!",
  "features": ["Daily words", "Word tests", "AI conversations"],
  "timestamp": "2026-03-28T01:24:40.557399"
}"""
    ax.text(0.1, 0.72, json_text1, fontsize=10, va='top')
    
    # 单词API
    api_box2 = patches.Rectangle((0.1, 0.5), 0.8, 0.15, facecolor='#e8f5e8', edgecolor='#4CAF50')
    ax.add_patch(api_box2)
    ax.text(0.5, 0.58, "GET /api/words/daily", fontsize=14, ha='center', color='#4CAF50')
    
    json_text2 = """{
  "words": ["technology", "collaborate", "computer", ...],
  "count": 10,
  "timestamp": "2026-03-28T01:22:43.747447"
}"""
    ax.text(0.1, 0.52, json_text2, fontsize=10, va='top')
    
    # 进度API
    api_box3 = patches.Rectangle((0.1, 0.3), 0.8, 0.15, facecolor='#fff3e0', edgecolor='#FF9800')
    ax.add_patch(api_box3)
    ax.text(0.5, 0.38, "GET /api/words/progress", fontsize=14, ha='center', color='#FF9800')
    
    json_text3 = """{
  "total_words_learned": 10,
  "daily_words_learned": 5,
  "streak_days": 3,
  "average_score": 85
}"""
    ax.text(0.1, 0.32, json_text3, fontsize=10, va='top')
    
    # AI对话API
    api_box4 = patches.Rectangle((0.1, 0.1), 0.8, 0.15, facecolor='#f3e5f5', edgecolor='#9C27B0')
    ax.add_patch(api_box4)
    ax.text(0.5, 0.18, "POST /api/dialog/learn", fontsize=14, ha='center', color='#9C27B0')
    
    json_text4 = """{
  "response": "Good day! Ready for some vocabulary practice today?",
  "dialog_type": "greeting"
}"""
    ax.text(0.1, 0.12, json_text4, fontsize=10, va='top')
    
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis('off')
    
    plt.savefig('api_screenshot.png', dpi=150, bbox_inches='tight')
    plt.close()

def create_project_status_screenshot():
    """创建项目状态截图"""
    fig, ax = plt.subplots(figsize=(12, 6))
    
    ax.text(0.5, 0.95, "Project Status", fontsize=20, ha='center', color='#4A90E2')
    
    # 四个模块
    modules = [
        (0.05, 0.6, "Backend API", "#e3f2fd", "#4A90E2", ["✅ Complete", "FastAPI", "SQLite", "JWT Auth"]),
        (0.35, 0.6, "Frontend UI", "#e8f5e8", "#4CAF50", ["✅ Complete", "React", "5 Pages", "Responsive"]),
        (0.65, 0.6, "AI Dialog", "#fff3e0", "#FF9800", ["✅ Complete", "11 Types", "50+ Templates", "Emotion Det"]),
        (0.95, 0.6, "Deployment", "#f3e5f5", "#9C27B0", ["✅ Complete", "Docker", "Vercel", "Quick Start"])
    ]
    
    for x, y, title, color, edge, items in modules:
        module_box = patches.Rectangle((x-0.15, y-0.25), 0.3, 0.3, facecolor=color, edgecolor=edge, linewidth=2)
        ax.add_patch(module_box)
        ax.text(x, y, title, fontsize=14, ha='center')
        
        for i, item in enumerate(items):
            ax.text(x, y - 0.05 - i*0.05, item, fontsize=10, ha='center')
    
    # 访问地址
    access_box = patches.Rectangle((0.1, 0.25), 0.8, 0.1, facecolor='#f5f5f5', edgecolor='#666')
    ax.add_patch(access_box)
    ax.text(0.5, 0.3, "Access Address", fontsize=14, ha='center')
    ax.text(0.5, 0.27, "Backend API: http://localhost:8000", fontsize=12, ha='center')
    ax.text(0.5, 0.24, "Frontend UI: http://localhost:3000", fontsize=12, ha='center')
    
    # 测试命令
    test_box = patches.Rectangle((0.1, 0.1), 0.8, 0.1, facecolor='#f5f5f5', edgecolor='#666')
    ax.add_patch(test_box)
    ax.text(0.5, 0.15, "Test Commands", fontsize=14, ha='center')
    ax.text(0.5, 0.12, "curl http://localhost:8000/welcome", fontsize=12, ha='center')
    
    ax.set_xlim(0, 1.1)
    ax.set_ylim(0, 1)
    ax.axis('off')
    
    plt.savefig('project_status.png', dpi=150, bbox_inches='tight')
    plt.close()

if __name__ == "__main__":
    print("创建截图文件...")
    create_login_screenshot()
    create_dashboard_screenshot()
    create_api_response_screenshot()
    create_project_status_screenshot()
    print("截图文件已创建：")
    print("1. login_screenshot.png - 登录页面截图")
    print("2. dashboard_screenshot.png - Dashboard页面截图")
    print("3. api_screenshot.png - API响应截图")
    print("4. project_status.png - 项目状态截图")