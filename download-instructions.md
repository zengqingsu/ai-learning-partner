# AI Learning Partner MVP 部署包下载指南

## 📦 项目文件清单

您可以下载以下所有文件到您的电脑上运行：

### **核心文件**：
1. `backend/` - 后端API代码
2. `frontend/` - 前端界面代码
3. `database/` - 数据库文件
4. `scripts/` - 部署脚本

### **必要文件列表**：

**后端API文件**：
```
backend/app.py                 # FastAPI主应用
backend/routes.py              # API路由
backend/simple_database.py     # SQLite数据库操作
backend/ai_dialog.py           # AI对话系统
backend/config.py              # 配置文件
backend/init_db.py             # 数据库初始化
backend/requirements.txt       # Python依赖
backend/Procfile               # Heroku部署配置
```

**前端界面文件**：
```
frontend/src/                  # React源代码
frontend/public/index.html     # HTML入口
frontend/package.json          # Node依赖配置
frontend/vite.config.js        # 开发配置
frontend/simple_index.html     # 备用HTML文件
```

**部署脚本文件**：
```
scripts/deploy_local.sh        # 本地部署脚本
scripts/deploy_production.sh   # 生产部署脚本
scripts/quick_start.sh         # 快速启动脚本
```

## 🚀 部署步骤

### **第一步：下载文件**
将以下文件下载到您的电脑：

```bash
# 创建项目目录
mkdir ai-learning-partner
cd ai-learning-partner
```

### **第二步：复制文件**
将上述文件复制到您的目录中

### **第三步：安装依赖**
```bash
# 安装Python依赖
pip3 install fastapi uvicorn python-jose passlib httpx sqlite3

# 安装Node.js依赖
npm install --prefix frontend
```

### **第四步：启动项目**
```bash
# 启动后端API
python3 backend/app.py

# 启动前端（在另一个终端）
npm start --prefix frontend
```

### **第五步：访问应用**
打开浏览器访问：
- 前端界面：http://localhost:3000
- 后端API：http://localhost:8000/welcome

## 💻 快速启动命令

您可以使用我为您准备的快速启动脚本：

```bash
# 复制以下脚本内容并保存为 deploy.sh
# 然后在终端运行：
./deploy.sh
```

**快速启动脚本内容**：
```bash
#!/bin/bash

echo "=== AI Learning Partner MVP 快速启动 ==="

# 检查依赖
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

# 检查端口占用
if netstat -tlnp | grep ":8000" &> /dev/null; then
    echo "端口8000已被占用，请先停止其他服务"
    exit 1
fi

if netstat -tlnp | grep ":3000" &> /dev/null; then
    echo "端口3000已被占用，请先停止其他服务"
    exit 1
fi

# 安装依赖
echo "安装Python依赖..."
pip3 install fastapi uvicorn python-jose passlib httpx sqlite3

echo "安装Node.js依赖..."
npm install --prefix frontend

# 启动后端
echo "启动后端API..."
python3 backend/app.py &
BACKEND_PID=$!
echo "后端PID: $BACKEND_PID"

# 等待后端启动
sleep 3

# 启动前端
echo "启动前端..."
npm start --prefix frontend &
FRONTEND_PID=$!
echo "前端PID: $FRONTEND_PID"

echo ""
echo "=== 部署完成 ==="
echo "后端API: http://localhost:8000"
echo "前端界面: http://localhost:3000"
echo ""
echo "=== 测试命令 ==="
echo "curl http://localhost:8000/welcome"
echo ""
echo "=== 停止服务 ==="
echo "kill $BACKEND_PID $FRONTEND_PID"
```

## 🔧 在线部署方案

如果您不想本地部署，可以使用在线方案：

### **方案A：GitHub + Vercel**
1. 上传代码到您的GitHub仓库
2. 在Vercel.com导入仓库部署前端
3. 在Heroku.com部署后端API

### **方案B：Docker部署**
1. 使用Docker Compose一键部署
2. 后端和前端都在容器中运行

## 📝 测试用户

**预置用户账号**：
```
用户名: testuser
密码: testpassword
邮箱: test@example.com
```

**API测试命令**：
```bash
# 用户登录
curl -X POST http://localhost:8000/api/users/login \
  -H "Content-Type: application/json" \
  -d '{"username": "testuser", "password": "testpassword"}'

# 获取每日单词
curl http://localhost:8000/api/words/daily \
  -H "Authorization: Bearer YOUR_TOKEN"
```

## 📞 技术支持

如果部署遇到问题，您可以：

1. **查看日志**：
```bash
# 查看后端日志
python3 backend/app.py

# 查看前端日志
npm start --prefix frontend
```

2. **常见问题**：
- 端口冲突：检查8000和3000端口是否被占用
- 依赖安装失败：使用pip和npm安装依赖
- 数据库问题：运行 python3 backend/init_db.py 重新初始化

3. **联系方式**：
随时可以提问部署过程中的任何问题！