#!/bin/bash

echo "=== AI Learning Partner MVP 本地部署 ==="

# 检查端口占用
echo "检查端口占用..."
if netstat -tlnp | grep ":8000" &> /dev/null; then
    echo "端口8000已被占用"
    echo "请先停止现有服务"
    exit 1
fi

if netstat -tlnp | grep ":3000" &> /dev/null; then
    echo "端口3000已被占用"
    echo "请先停止现有服务"
    exit 1
fi

# 检查依赖
echo "检查Python依赖..."
pip3 list | grep "fastapi" &> /dev/null || pip3 install fastapi uvicorn python-jose passlib httpx sqlite3

echo "检查Node.js依赖..."
if [ ! -d "frontend/node_modules" ]; then
    echo "安装前端依赖..."
    npm install --prefix frontend
fi

# 启动后端
echo "启动后端API..."
python3 backend/app.py &
BACKEND_PID=$!
echo "后端PID: $BACKEND_PID"

# 等待后端启动
sleep 3

# 测试后端
echo "测试后端API..."
curl -s http://localhost:8000/welcome | jq '.message' || echo "后端API可能未正常启动"

# 启动前端
echo "启动前端..."
npm start --prefix frontend &
FRONTEND_PID=$!
echo "前端PID: $FRONTEND_PID"

# 等待前端启动
sleep 5

# 显示部署信息
echo "=== 部署完成 ==="
echo ""
echo "后端API: http://localhost:8000"
echo "前端应用: http://localhost:3000"
echo ""
echo "测试用户:"
echo "用户名: testuser"
echo "密码: testpassword"
echo ""
echo "API测试命令:"
echo "curl http://localhost:8000/welcome"
echo ""
echo "快速部署检查: ./scripts/quick_start.sh"
echo ""
echo "停止服务: kill $BACKEND_PID $FRONTEND_PID"
echo ""