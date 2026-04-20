# AI Learning Partner MVP - 部署指南

## 🚀 快速部署

### 1. 本地部署（最简单）

```bash
# 1. 确保后端服务运行
python3 backend/app.py

# 2. 启动前端开发服务器
npm start --prefix frontend

# 3. 访问应用
# 后端API: http://localhost:8000
# 前端界面: http://localhost:3000
```

### 2. Docker部署

```bash
# 1. 构建Docker镜像
docker-compose build

# 2. 启动Docker容器
docker-compose up -d

# 3. 查看服务状态
docker-compose ps

# 4. 停止服务
docker-compose down
```

### 3. 一键部署脚本

```bash
./scripts/deploy_local.sh
```

## 📋 部署检查清单

### ✅ 后端检查
1. Python3已安装
2. FastAPI依赖已安装
3. SQLite数据库已初始化
4. 后端API服务在端口8000运行

### ✅ 前端检查
1. Node.js已安装
2. React依赖已安装
3. 前端开发服务器在端口3000运行
4. API代理配置正确

### ✅ 数据库检查
1. 数据库文件存在
2. 测试用户数据已创建
3. 单词数据已导入
4. 学习记录表已创建

## 🔗 访问地址

### 后端API地址
- http://localhost:8000
- http://localhost:8000/welcome
- http://localhost:8000/api/info

### 前端应用地址
- http://localhost:3000

## 📊 测试用户

### 已创建的用户
1. **大学生用户** (10个)
   - student1, student2, ..., student10
   - 密码: password123, password456, ...

2. **上班族用户** (5个)
   - worker1, worker2, ..., worker5
   - 密码: workpass123, workpass456, ...

3. **家长用户** (5个)
   - parent1, parent2, ..., parent5
   - 密码: familypass1, familypass2, ...

### 默认测试用户
- username: `testuser`
- password: `testpassword`

## 🧪 API测试命令

```bash
# 欢迎信息
curl http://localhost:8000/welcome

# 注册用户
curl -X POST http://localhost:8000/api/users/register \
  -H "Content-Type: application/json" \
  -d '{"username": "demo", "email": "demo@example.com", "password": "demo123"}'

# 登录用户
curl -X POST http://localhost:8000/api/users/login \
  -H "Content-Type: application/json" \
  -d '{"username": "testuser", "password": "testpassword"}'

# 获取每日单词
curl http://localhost:8000/api/words/daily \
  -H "Authorization: Bearer YOUR_TOKEN"

# AI对话
curl -X POST http://localhost:8000/api/dialog/learn \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"input": "你好，我今天学习了新单词"}'
```

## 📁 项目结构

```
ai-learning-partner/
├── backend/                    # 后端API
│   ├── app.py                  # FastAPI主应用
│   ├── routes.py               # API路由
│   ├── simple_database.py      # SQLite数据库
│   ├── ai_dialog.py            # AI对话系统
│   ├── requirements.txt        # Python依赖
│   └── Procfile                # Heroku部署配置
├── frontend/                   # 前端界面
│   ├── src/
│   │   ├── pages/              # 5个功能页面
│   │   ├── services/api.js     # API服务
│   │   ├── App.js              # React应用
│   │   ├── index.js            # 入口文件
│   ├── package.json            # Node依赖
│   ├── vite.config.js          # Vite配置
│   └── vercel.json             # Vercel部署配置
├── database/
│   ├── database.sqlite         # SQLite数据库
│   └── init_db.py             # 数据库初始化
├── scripts/
│   ├── deploy_local.sh         # 本地部署脚本
│   ├── deploy_production.sh    # 生产部署脚本
│   └── quick_start.sh          # 快速启动脚本
├── Dockerfile                  # Docker部署
├── docker-compose.yml          # Docker编排
├── README.md                   # 项目文档
├── README_RUNNING.md          # 运行指南
├── README_DEPLOY.md           # 部署指南
└── FINAL_REPORT.md            # 最终报告
```

## 🌐 生产部署配置

### Heroku后端部署
```bash
# 创建Heroku应用
heroku create ai-learning-partner

# 部署到Heroku
git push heroku main

# 配置环境变量
heroku config:set SECRET_KEY=your-production-key
heroku config:set DATABASE_URL=postgres://...
```

### Vercel前端部署
```bash
# 创建Vercel项目
vercel

# 配置环境变量
vercel env add API_URL <后端API地址>
```

### AWS部署
```bash
# Lambda函数 + S3 + RDS
# 需要配置：
# - Lambda函数处理API请求
# - S3存储前端静态文件
# - RDS PostgreSQL数据库
```

## 🔧 故障排除

### 常见问题

1. **端口冲突**
```bash
# 检查端口占用
netstat -tlnp | grep :8000
netstat -tlnp | grep :3000
```

2. **Python依赖错误**
```bash
# 安装虚拟环境依赖
pip3 install fastapi uvicorn python-jose passlib httpx
```

3. **Node依赖错误**
```bash
# 重新安装依赖
npm install --prefix frontend
```

4. **SQLite数据库错误**
```bash
# 重新初始化数据库
python3 backend/init_db.py
```

## 📞 技术支持

### 联系信息
- 技术支持邮箱：support@example.com
- 项目仓库：<repository_url>
- API文档：http://localhost:8000/docs

### 问题反馈
- API错误：查看后端日志
- 前端错误：查看浏览器Console
- 数据库错误：检查数据库文件权限

## 🎯 最终部署状态

✅ **后端API**：运行在端口8000
✅ **前端应用**：React开发服务器在端口3000
✅ **数据库**：SQLite数据库已初始化
✅ **AI对话系统**：扩展模板库已部署
✅ **测试用户**：20个用户已创建
✅ **完整功能**：所有API接口已测试通过

**项目已完全部署完成，可以开始用户测试！**