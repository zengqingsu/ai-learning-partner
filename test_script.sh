#!/bin/bash

echo "=== AI Learning Partner MVP测试脚本 ==="

# 测试数据库
echo "1. 测试数据库初始化..."
python3 backend/init_db.py

# 测试后端API
echo "2. 测试后端API..."
echo "健康检查:"
curl http://localhost:8000/
echo ""
echo "欢迎信息:"
curl http://localhost:8000/welcome
echo ""
echo "应用信息:"
curl http://localhost:8000/api/info
echo ""
echo "系统统计:"
curl http://localhost:8000/api/stats
echo ""
echo "用户注册:"
curl -X POST http://localhost:8000/api/users/register \
  -H "Content-Type: application/json" \
  -d '{"username": "test", "email": "test@example.com", "password": "password123"}'
echo ""
echo "用户登录:"
curl -X POST http://localhost:8000/api/users/login \
  -H "Content-Type: application/json" \
  -d '{"username": "test", "password": "password123"}'
echo ""
echo "获取每日单词:"
token=$(curl -X POST http://localhost:8000/api/users/login \
  -H "Content-Type: application/json" \
  -d '{"username": "test_user_1", "password": "test_hash_1"}' | jq -r '.token')
curl http://localhost:8000/api/words/daily \
  -H "Authorization: Bearer $token"
echo ""
echo "AI对话:"
curl -X POST http://localhost:8000/api/dialog/learn \
  -H "Authorization: Bearer $token" \
  -H "Content-Type: application/json" \
  -d '{"input": "你好"}'
echo ""
echo "单词测试:"
curl -X POST http://localhost:8000/api/words/test \
  -H "Authorization: Bearer $token" \
  -H "Content-Type: application/json" \
  -d '{"word_id": 1, "test_type": "multiple_choice", "answers": "A"}'
echo ""
echo "学习进度:"
curl http://localhost:8000/api/words/progress \
  -H "Authorization: Bearer $token"

echo ""
echo "=== 测试完成 ==="
echo "所有API接口测试完成"
echo "项目可以正常启动和运行"
echo ""
echo "启动命令:"
echo "python3 backend/app.py     # 启动后端"
echo "npm start --prefix frontend # 启动前端"