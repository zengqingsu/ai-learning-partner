# 项目结构

## 目录结构

```
ai-learning-partner/
├── backend/                    # 后端代码
│   ├── app.py                  # FastAPI主应用
│   ├── database.py            # 数据库操作
│   ├── models.py               # 数据模型
│   ├── routes.py               # API路由
│   ├── utils.py                # 工具函数
│   ├── config.py               # 配置管理
│   ├── ai_dialog.py            # AI对话处理
│   └── requirements.txt         # Python依赖
├── frontend/                   # 前端代码
│   ├── src/
│   │   ├── components/         # 组件
│   │   ├── pages/              # 页面
│   │   ├── services/           # API服务
│   │   ├── utils/              # 工具函数
│   │   ├── App.js              # 主应用
│   │   └── index.js            # 入口文件
│   ├── public/
│   │   └── index.html          # HTML文件
│   ├── package.json            # 前端依赖
│   └── vite.config.js          # Vite配置
├── database/                   # 数据库相关
│   ├── init_db.py              # 数据库初始化
│   ├── seed_words.py           # 单词数据导入
│   └── database.sqlite         # SQLite数据库文件
├── scripts/                    # 脚本文件
│   ├── deploy.sh               # 部署脚本
│   ├── test.sh                 # 测试脚本
│   └── backup.sh               # 备份脚本
├── docker-compose.yml          # Docker Compose配置
├── README.md                   # 项目文档
├── project_structure.md        # 项目结构文档
└── .gitignore                  # Git忽略文件
```

## 简化技术栈说明

### 后端简化方案
**数据库**：
- **MVP阶段**：使用SQLite，无需PostgreSQL
- **简化理由**：SQLite轻量、简单、无需配置

**缓存**：
- **MVP阶段**：暂不使用Redis缓存
- **简化理由**：MVP阶段数据量小，暂不需要缓存

**AI服务**：
- **MVP阶段**：使用OpenAI API，暂不自定义模型
- **简化理由**：OpenAI API足够用于MVP对话功能

### 前端简化方案
**框架**：
- **MVP阶段**：React + Vite，暂不使用复杂框架
- **简化理由**：Vite轻量、速度快、配置简单

**移动端**：
- **MVP阶段**：暂不考虑微信小程序
- **简化理由**：MVP先验证Web版本，后续扩展小程序

**部署**：
- **MVP阶段**：Heroku/Vercel简单部署
- **简化理由**：无需复杂服务器配置

## 模块功能说明

### 后端模块
1. **app.py**：FastAPI主应用入口
2. **database.py**：数据库连接和操作
3. **models.py**：数据模型定义
4. **routes.py**：API路由定义
5. **utils.py**：工具函数
6. **config.py**：配置管理
7. **ai_dialog.py**：AI对话处理逻辑

### 前端模块
1. **components/**：React组件
2. **pages/**：页面组件
3. **services/**：API调用服务
4. **utils/**：前端工具函数
5. **App.js**：React主应用
6. **index.js**：React入口文件

### 数据库模块
1. **init_db.py**：数据库初始化脚本
2. **seed_words.py**：单词数据导入脚本
3. **database.sqlite**：SQLite数据库文件

### 脚本模块
1. **deploy.sh**：部署脚本
2. **test.sh**：测试脚本
3. **backup.sh**：备份脚本

## 简化开发流程

### 单人开发流程
```
阶段1：后端基础开发 → 前端基础开发 → 数据库开发
阶段2：API开发 → 前端界面开发 → AI对话开发
阶段3：功能整合 → 界面美化 → 测试优化
```

### 开发优先级
**优先级1**：
1. 用户注册/登录系统
2. 单词管理系统
3. 基础AI对话功能

**优先级2**：
1. 单词测试系统
2. 学习进度系统
3. 界面美化

**优先级3**：
1. 对话模板完善
2. 成就系统
3. 性能优化

## 进度跟踪方法

### 每日进度记录
```
使用Git提交记录跟踪进度
每日完成一个主要功能模块
每晚提交代码并记录进度
```

### 进度检查点
```
第7天：基础框架完成检查
第21天：核心功能完成检查
第35天：界面开发完成检查
第50天：AI对话完成检查
第60天：测试优化完成检查
第75天：MVP发布完成检查
```

## 单人开发注意事项

### 代码质量
```
使用代码规范检查工具
编写简单单元测试
保持代码简洁
定期备份代码
```

### 测试策略
```
功能完成后立即测试
使用简单测试脚本
用户反馈快速响应
```

### 部署策略
```
使用简单部署方案
暂不考虑复杂配置
快速部署MVP版本
```

## 资源限制说明

### 硬件资源
```
开发环境：本地开发
服务器：Heroku/Vercel免费版
数据库：SQLite本地文件
AI服务：OpenAI API（月费）
```

### 时间资源
```
单人开发：75天
每日工作时间：8小时
每日进度：1-2个功能模块
```

### 成本资源
```
开发成本：无（个人开发）
服务器成本：免费或低成本
AI服务成本：OpenAI API费用
维护成本：个人维护
```