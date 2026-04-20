#!/bin/bash

# AI Learning Partner MVP 部署脚本

echo "=== AI Learning Partner MVP 部署 ==="

# 1. 检查依赖
echo "1. 检查系统依赖..."
if ! command -v python3 &> /dev/null; then
    echo "❌ Python3 未安装"
    exit 1
fi
if ! command -v npm &> /dev/null; then
    echo "❌ Node.js/npm 未安装"
    exit 1
fi
echo "✓ Python3 已安装"
echo "✓ Node.js/npm 已安装"

# 2. 检查项目结构
echo "2. 检查项目结构..."
if [ ! -f "backend/app.py" ]; then
    echo "❌ backend/app.py 不存在"
    exit 1
fi
if [ ! -f "frontend/src/App.js" ]; then
    echo "❌ frontend/src/App.js 不存在"
    exit 1
fi
echo "✓ 项目结构完整"

# 3. 安装后端依赖
echo "3. 安装后端依赖..."
if [ ! -f "backend/requirements.txt" ]; then
    echo "❌ backend/requirements.txt 不存在"
    exit 1
fi
pip3 install -r backend/requirements.txt
echo "✓ 后端依赖安装完成"

# 4. 安装前端依赖
echo "4. 安装前端依赖..."
if [ ! -f "frontend/package.json" ]; then
    echo "❌ frontend/package.json 不存在"
    exit 1
fi
npm install --prefix frontend
echo "✓ 前端依赖安装完成"

# 5. 检查数据库
echo "5. 初始化数据库..."
if [ ! -f "database.sqlite" ]; then
    echo "❌ database.sqlite 不存在，正在初始化..."
    python3 backend/init_db.py
fi
echo "✓ 数据库已初始化"

# 6. 启动后端服务
echo "6. 启动后端API服务..."
if pgrep -f "python.*app.py" &> /dev/null; then
    echo "后端服务已在运行"
else
    echo "正在启动后端服务..."
    python3 backend/app.py &
    echo "✓ 后端服务启动完成"
fi

# 7. 启动前端服务
echo "7. 启动前端服务..."
if [ ! -d "frontend/dist" ]; then
    echo "正在构建前端..."
    npm run build --prefix frontend
fi

# 可选：启动开发服务器
echo "8. 可选启动前端开发服务器..."
echo "若要启动前端开发服务器，请运行："
echo "npm start --prefix frontend"

# 9. 部署方式说明
echo "9. 部署方式说明："
echo ""
echo "=== 部署方式 ==="
echo ""
echo "A. 本地部署（最简单）："
echo "   1. 运行本脚本 ./deploy.sh"
echo "   2. 后端API运行在：http://localhost:8000"
echo "   3. 前端开发模式：http://localhost:3000"
echo ""
echo "B. Docker部署："
echo "   1. 运行 docker-compose up -d"
echo "   2. 后端：localhost:8000"
echo "   3. 前端：localhost:3000"
echo ""
echo "C. Vercel部署（推荐）："
echo "   1. 前端部署到 Vercel"
echo "   2. 后端部署到 Heroku/ AWS Lambda"
echo "   3. 配置环境变量"
echo ""
echo "=== 部署检查 ==="
echo ""
echo "✔ 后端API检查："
curl -s http://localhost:8000/welcome | jq '.message'
echo ""
echo "✔ 前端服务检查："
echo "确保前端依赖安装完成"
echo ""
echo "=== 生产部署建议 ==="
echo ""
echo "1. 数据库："
echo "   - 本地使用 SQLite（当前方案）"
echo "   - 生产环境建议使用 PostgreSQL"
echo ""
echo "2. 后端服务："
echo "   - 使用 Gunicorn 替代默认服务"
echo "   - 增加日志记录"
echo "   - 设置环境变量"
echo ""
echo "3. 前端部署："
echo "   - 使用生产模式构建"
echo "   - 配置反向代理"
echo "   - 设置 HTTPS"
echo ""
echo "=== 快速启动 ==="
echo ""
echo "如果您想立即测试，请使用："
echo "./scripts/quick_start.sh"
echo ""
echo "=== 部署完成 ==="