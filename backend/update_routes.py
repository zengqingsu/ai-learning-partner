#!/usr/bin/env python3
"""
更新路由文件，添加性能监控装饰器
"""

import os

def add_monitoring_decorator():
    file_path = "/root/.openclaw/workspace/ai-learning-partner/backend/routes.py"
    
    with open(file_path, 'r') as f:
        content = f.read()
    
    # 添加import语句
    if "from monitoring import monitor_performance" not in content:
        lines = content.split('\n')
        for i, line in enumerate(lines):
            if line.startswith("from fastapi import"):
                # 在import块后添加monitoring导入
                lines.insert(i + 1, "from monitoring import monitor_performance")
                break
        
        content = '\n'.join(lines)
    
    # 添加装饰器到每个API端点
    endpoints_to_monitor = [
        "/users/register",
        "/users/login",
        "/users/profile",
        "/words/daily",
        "/words/test",
        "/words/progress",
        "/dialog/learn",
        "/dialog/history",
        "/stats",
        "/monitoring"
    ]
    
    # 为每个端点添加装饰器
    for endpoint in endpoints_to_monitor:
        pattern = f'@router.get("{endpoint}")\nasync def'
        decorator_pattern = f'@router.get("{endpoint}")'
        
        if decorator_pattern in content:
            # 在路由装饰器前添加性能监控装饰器
            lines = content.split('\n')
            for i, line in enumerate(lines):
                if line.startswith(decorator_pattern):
                    # 添加性能监控装饰器
                    if not "@monitor_performance" in lines[i-1]:
                        lines.insert(i, f'@monitor_performance("{endpoint}")')
                        content = '\n'.join(lines)
                        break
    
    # 更新app.py导入
    with open(file_path, 'w') as f:
        f.write(content)
    
    print("路由文件更新完成")

def update_app_file():
    file_path = "/root/.openclaw/workspace/ai-learning-partner/backend/app.py"
    
    with open(file_path, 'r') as f:
        content = f.read()
    
    # 添加性能监控路由
    lines = content.split('\n')
    for i, line in enumerate(lines):
        if 'app.include_router(router, prefix="/api")' in line:
            # 添加性能监控路由
            lines.insert(i, "from routes_performance import router_performance")
            lines.insert(i + 2, "app.include_router(router_performance, prefix="/api")")
            content = '\n'.join(lines)
            break
    
    with open(file_path, 'w') as f:
        f.write(content)
    
    print("app.py文件更新完成")

if __name__ == "__main__":
    add_monitoring_decorator()
    update_app_file()
    print("性能监控集成完成")