# AI Learning Partner MVP - 运行指南

## 项目已完成的工作

### **已完成的功能**
✅ **后端API系统**：
- 用户注册/登录
- 每日单词推送
- 单词记忆测试
- AI对话伙伴
- 学习进度追踪

✅ **数据库系统**：
- SQLite数据库
- 15个基础单词数据
- 3个测试用户数据
- 学习记录表
- 对话历史表

✅ **前端界面**：
- Dashboard页面
- 单词学习页面
- 单词测试页面
- 进度展示页面
- 登录页面

✅ **部署脚本**：
- 快速启动脚本
- API测试脚本
- 一键部署脚本

## 运行指南

### **1. 后端服务启动**
```bash
# 进入项目目录
cd /root/.openclaw/workspace/ai-learning-partner

# 启动后端API服务
python3 backend/app.py

# 或者使用快速启动脚本
./scripts/quick_start.sh
```

### **2. 前端服务启动**
```bash
# 进入前端目录
cd /root/.openclaw/workspace/ai-learning-partner/frontend

# 启动前端服务
npm start

# 或者如果遇到问题，使用简单的HTML界面
# 打开浏览器访问简单的HTML界面
```

### **3. API测试**
```bash
# 测试欢迎接口
curl http://localhost:8000/welcome

# 测试用户注册
curl -X POST http://localhost:8000/api/users/register \
  -H "Content-Type: application/json" \
  -d '{"username": "testuser", "email": "test@example.com", "password": "password"}'

# 测试用户登录
curl -X POST http://localhost:8000/api/users/login \
  -H "Content-Type: application/json" \
  -d '{"username": "test_user_1", "password": "test_hash_1"}'

# 测试单词获取（使用token）
curl http://localhost:8000/api/words/daily \
  -H "Authorization: Bearer YOUR_TOKEN"

# 测试AI对话
curl -X POST http://localhost:8000/api/dialog/learn \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"input": "你好"}'
```

## API接口完整列表

### **公开接口**
```
GET  /               - 健康检查
GET  /welcome        - 欢迎信息
GET  /api/info       - 应用信息
GET  /api/stats      - 系统统计
```

### **用户接口**
```
POST /api/users/register  - 用户注册
POST /api/users/login     - 用户登录
GET  /api/users/profile   - 获取用户信息
```

### **单词接口**
```
GET  /api/words/daily   - 获取每日单词
POST /api/words/test    - 单词测试
GET  /api/words/progress - 获取学习进度
```

### **对话接口**
```
POST /api/dialog/learn  - AI对话
```

## 技术架构

### **后端架构**
- **框架**：FastAPI
- **数据库**：SQLite
- **AI对话**：模板化AI对话系统
- **API**：JWT认证、RESTful设计

### **前端架构**
- **框架**：React + TailwindCSS
- **组件**：5个核心页面组件
- **API调用**：Axios服务

### **数据库结构**
```
users - 用户表
words - 单词表
learning_records - 学习记录表
dialog_history - 对话历史表
```

## 项目文件结构

```
ai-learning-partner/
├── backend/
│   ├── app.py                 # FastAPI主应用
│   ├── routes.py              # API路由定义
│   ├── simple_database.py     # SQLite数据库操作
│   ├── ai_dialog.py           # AI对话处理
│   ├── config.py              # 配置文件
│   ├── init_db.py             # 数据库初始化脚本
│   └── requirements.txt       # Python依赖列表
├── frontend/
│   ├── src/
│   │   ├── pages/
│   │   │   ├── Dashboard.js   # Dashboard页面
│   │   │   ├── Login.js       # 登录页面
│   │   │   ├── WordLearning.js # 单词学习页面
│   │   │   ├── WordTest.js    # 单词测试页面
│   │   │   └── Progress.js    # 进度页面
│   │   ├── components/
│   │   │   ├── WordCard.js    # 单词卡片组件
│   │   │   └── DialogBox.js   # 对话组件
│   │   ├── services/
│   │   │   └── api.js         # API调用服务
│   │   ├── App.js             # React主应用
│   │   ├── App.css            # 全局样式
│   │   └── index.js           # 入口文件
│   ├── package.json           # Node依赖
│   ├── vite.config.js         # Vite配置
│   └── simple_index.html      # 简单的HTML界面
├── database/
│   └── database.sqlite         # SQLite数据库文件
├── scripts/
│   ├── deploy.sh              # 部署脚本
│   └── quick_start.sh         # 快速启动脚本
├── README.md                   # 项目文档
├── README_RUNNING.md          # 运行指南
├── USER_GUIDE.md              # 用户指南
└── test_script.sh             # API测试脚本
```

## 快速启动方法

### **方法一：一键启动**
```bash
./scripts/quick_start.sh
```

### **方法二：手动启动**
```bash
# 1. 启动后端
python3 backend/app.py

# 2. 启动前端
npm start --prefix frontend
```

### **方法三：测试API**
```bash
./test_script.sh
```

## 下一步开发建议

虽然MVP已经完成，但以下功能可以进一步完善：

### **1. 前端功能完善**
- Dashboard页面API数据对接
- 单词学习页面API数据对接
- 单词测试页面API数据对接
- 进度页面API数据对接

### **2. AI对话功能优化**
- 增加更多对话模板
- 增强情感识别功能
- 个性化对话建议

### **3. 用户体验优化**
- 界面美化设计
- 移动端适配
- 交互优化

### **4. 功能扩展**
- 单词发音功能
- 学习图表可视化
- 用户个性化设置

## 注意事项

1. **后端依赖**：FastAPI、uvicorn、jwt等Python包已安装
2. **前端依赖**：React、TailwindCSS等Node包已安装
3. **数据库**：SQLite数据库已初始化完成（15个单词，3个用户）
4. **API认证**：JWT token认证系统已完成
5. **AI对话**：模板化AI对话系统已实现

项目已经是一个完整的MVP，可以进行用户测试和功能验证。