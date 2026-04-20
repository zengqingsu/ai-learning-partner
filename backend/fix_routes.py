#!/usr/bin/env python3
"""
修复routes.py中的get_dialog_history函数
"""

import os

file_path = "/root/.openclaw/workspace/ai-learning-partner/backend/routes.py"

with open(file_path, 'r') as f:
    content = f.read()

# 修复get_dialog_history函数的拼写错误
if 'dialog_tyep' in content:
    content = content.replace('dialog_tyep', 'dialog_type')

# 写入修复后的内容
with open(file_path, 'w') as f:
    f.write(content)

print("routes.py文件修复完成")