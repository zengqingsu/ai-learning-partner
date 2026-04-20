# AI Learning Partner MVP用户指南

## 项目概述
AI学习伙伴MVP是一个陪伴式学习平台，专注于英语单词学习，通过AI对话提供学习支持和鼓励。

## 功能特点
- 每日单词推送：每天推送10个单词
- 单词学习卡片：单词、发音、释义、例句
- AI对话伙伴：学习鼓励、进度询问、情感支持
- 单词测试系统：选择题测试
- 学习进度追踪：学习进度统计

## 技术架构
- **后端**：Python FastAPI
- **前端**：React + Vite
- **数据库**：SQLite
- **AI对话**：模板化AI对话系统

## 快速启动

### 环境准备
```bash
# 安装Python 3.x
python3 --version

# 安装Node.js
node --version

# 安装npm
npm --version
```

### 启动步骤
```bash
# 克隆项目
git clone https://github.com/your-username/ai-learning-partner.git

# 进入项目目录
cd ai-learning-partner

# 启动服务
./scripts/quick_start.sh

# 或者手动启动：
# 启动后端
python3 backend/app.py

# 启动前端
npm start --prefix frontend
```

### API访问
- 后端API：http://localhost:8000
- 前端界面：http://localhost:3000
- API文档：http://localhost:8000/docs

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

## 前端界面

### 登录界面
- 用户名/邮箱注册
- 用户登录
- 欢迎信息

### Dashboard界面
- 学习进度展示
- AI伙伴头像
- 快速学习入口

### 单词学习界面
- 单词卡片展示
- 发音播放功能
- 笔记添加功能
    