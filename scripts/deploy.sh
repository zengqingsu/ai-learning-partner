#!/bin/bash

# AI Learning Partner MVP部署脚本

echo "=== AI Learning Partner MVP部署 ==="

# 步骤1：检查环境
echo "1. 检查环境..."
python3 --version
node --version
npm --version

# 步骤2：安装Python依赖
echo "2. 安装Python依赖..."
pip3 install -r backend/requirements.txt

# 步骤3：安装Node依赖
echo "3. 安装Node依赖..."
npm install --prefix frontend

# 步骤4：初始化数据库
echo "4. 初始化数据库..."
python3 database/init_db.py

# 步骤5：导入单词数据
echo "5. 导入单词数据..."
python3 database/seed_words.py

# 步骤6：创建测试用户
echo "6. 创建测试用户..."
python3 database/create_test_users.py

# 步骤7：启动后端服务
echo "7. 启动后端服务..."
python3 backend/app.py &
backend_pid=$!
echo "后端服务启动PID: $backend_pid"

# 步骤8：启动前端服务
echo "8. 启动前端服务..."
npm start --prefix frontend &
frontend_pid=$!
echo "前端服务启动PID: $frontend_pid"

echo "=== 部署完成 ==="
echo "后端服务: http://localhost:8000"
echo "前端服务: http://localhost:3000"

# 等待服务启动
sleep 5

echo "=== 测试API ==="
curl http://localhost:8000/
curl http://localhost:8000/welcome

# 保持脚本运行
read -p "Press Enter to stop services..."

kill $backend_pid
kill $frontend_pid

echo "=== 服务已停止 ==="