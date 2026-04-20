# AI Learning Partner - MVP

## 项目概述
AI学习伙伴MVP是一个陪伴式学习平台，专注于英语单词学习，通过AI对话提供学习支持和鼓励。

## 技术架构

### 后端架构
- **框架**：Python FastAPI
- **数据库**：SQLite（MVP阶段简化）
- **AI服务**：对话模板系统（简化版）

### 前端架构
- **框架**：React
- **UI库**：TailwindCSS
- **状态管理**：React Context
- **部署**：Vercel/Heroku

### 数据库设计
- 用户表
- 单词表
- 学习记录表
- 对话历史表

### API设计
- 用户管理API
- 单词管理API
- 学习记录API
- 对话管理API

## 功能列表

### MVP核心功能
1. **单词学习**
   - 每日单词推送
   - 单词记忆测试
   - 学习进度追踪

2. **AI对话**
   - 基础对话功能
   - 学习鼓励功能
   - 进度询问功能

3. **用户系统**
   - 用户注册/登录
   - 学习进度查看

### MVP界面
1. **Dashboard**
   - 学习进度展示
   - 快速学习入口
   - AI伙伴头像

2. **单词学习页面**
   - 单词卡片展示
   - 发音播放功能
   - 例句展示

3. **单词测试页面**
   - 选择题测试

4. **对话页面**
   - 对话历史显示
   - 用户输入框
   - AI回应显示

## 快速启动

### 环境准备
```bash
# 确保安装了Python 3.x
python3 --version

# 确保安装了Node.js
node --version
```

### 快速启动
```bash
# 启动脚本
./scripts/quick_start.sh

# 或者手动启动：

# 启动后端
python3 backend/app.py

# 启动前端
npm start --prefix frontend
```

### 安装依赖
```bash
# Python依赖
pip3 install fastapi uvicorn

# Node依赖
npm install --prefix frontend
```

## API接口

### 用户API
- `/api/users/register` - 用户注册
- `/api/users/login` - 用户登录
- `/api/users/profile` - 获取用户信息

### 单词API
- `/api/words/daily` - 获取每日单词
- `/api/words/test` - 单词测试
- `/api/words/progress` - 获取学习进度

### 对话API
- `/api/dialog/learn` - 学习对话

### 其他API
- `/api/welcome` - 欢迎信息
- `/api/info` - 应用信息
- `/api/stats` - 系统统计

## 使用方法

### 用户注册
```bash
curl -X POST http://localhost:8000/api/users/register \
  -H "Content-Type: application/json" \
  -d '{"username": "testuser", "email": "test@example.com", "password": "password"}'
```

### 用户登录
```bash
curl -X POST http://localhost:8000/api/users/login \
  -H "Content-Type: application/json" \
  -d '{"username": "testuser", "password": "password"}'
```

### 获取每日单词
```bash
curl http://localhost:8000/api/words/daily \
  -H "Authorization: Bearer YOUR_TOKEN"
```

### AI对话
```bash
curl -X POST http://localhost:8000/api/dialog/learn \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"input": "你好"}'
```

## 项目结构

```
ai-learning-partner/
├── backend/                    # 后端代码
│   ├── app.py                  # FastAPI主应用
│   ├── routes.py               # API路由
│   ├── config.py               # 配置管理
│   ├── simple_database.py      # 简化数据库
│   ├── ai_dialog.py            # AI对话处理
│   └── requirements.txt        # Python依赖
├── frontend/                   # 前端代码
│   ├── src/
│   │   ├── components/         # 组件
│   │   ├── pages/              # 页面
│   │   ├── App.js              # 主应用
│   │   └── index.js            # 入口文件
│   ├── package.json            # 前端依赖
│   └── vite.config.js          # Vite配置
├── database/                   # 数据库相关
│   ├── init_db.py              # 数据库初始化
│   ├── seed_words.py           # 单词数据导入
│   ├── create_test_users.py    # 创建测试用户
│   └── database.sqlite         # SQLite数据库文件
├── scripts/                    # 脚本文件
│   ├── deploy.sh               # 部署脚本
│   └── quick_start.sh          # 快速启动脚本
├── README.md                   # 项目文档
├── USER_GUIDE.md               # 用户指南
└── docker-compose.yml          # Docker配置
```

## 许可证
MIT License