# 微信小程序开发计划

## 项目概述
将 AI Learning Partner MVP 功能移植到微信小程序

## 技术选型
- **方案A**: uni-app (Vue) - 跨平台，可同时输出小程序/H5/App
- **方案B**: 微信原生开发 - 更轻量，但需单独开发
- **方案C**: Taro (React) - React语法，跨平台

**建议**: 方案A (uni-app)，因为：
1. 与现有 React 代码逻辑可以参考
2. 支持多端发布
3. 开发效率高

## 待迁移功能清单

### 第一阶段：核心功能
1. 用户登录/注册
2. 单词学习（单词卡片展示）
3. 单词测试（选择题模式）
4. AI 对话（情感识别+记忆）

### 第二阶段：增强功能
5. 学习进度统计
6. 对话历史查询
7. 离线缓存支持
8. 性能监控面板

## 目录结构
```
wechat-miniprogram/
├── pages/
│   ├── index/          # 首页/登录
│   ├── word-learning/ # 单词学习
│   ├── word-test/     # 单词测试
│   ├── dialog/        # AI对话
│   └── progress/      # 学习进度
├── components/        # 组件
├── utils/             # 工具函数
├── services/          # API服务
└── app.js             # 应用入口
```

## 下一步
1. 确认技术选型（uni-app/原生/Taro）
2. 确定小程序名称和 AppID
3. 开始搭建项目结构