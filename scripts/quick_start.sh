#!/bin/bash

# AI Learning Partner MVP快速启动脚本

echo "=== AI Learning Partner MVP快速启动 ==="

# 设置环境变量
export SECRET_KEY="your_secret_key"
export OPENAI_API_KEY="your_api_key_here"

# 启动后端服务
echo "启动后端服务..."
python3 backend/app.py &
BACKEND_PID=$!

# 等待后端服务启动
sleep 3

# 启动前端服务
echo "启动前端服务..."
npm start --prefix frontend &
FRONTEND_PID=$!

echo "=== 服务启动完成 ==="
echo "后端服务PID: $BACKEND_PID"
echo "前端服务PID: $FRONTEND_PID"
echo "后端API: http://localhost:8000"
echo "前端界面: http://localhost:3000"

echo "=== API测试 ==="
echo "尝试访问API:"
curl http://localhost:8000/

echo "=== 注意事项 ==="
echo "1. 如果需要修改配置，请编辑backend/config.py"
echo "2. 如果需要导入更多单词，请运行database/seed_words.py"
echo "3. 如果需要创建更多测试用户，请运行database/create_test_users.py"

# 等待用户输入
echo "按Ctrl+C停止服务"

# 等待脚本结束
wait