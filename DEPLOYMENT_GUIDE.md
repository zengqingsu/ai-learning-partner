# AI Learning Partner MVP 部署指南

## 项目概述

AI Learning Partner MVP是一个完整的单词学习平台，包含：

- **后端API**：FastAPI服务，提供用户管理、单词学习、AI对话等功能
- **前端界面**：React应用，提供用户友好的界面
- **数据库**：SQLite数据库（MVP阶段），支持用户数据和单词数据存储

## 部署方式

### 1. 本地部署（最简单）

```bash
# 克隆项目
git clone <repository_url>
cd ai-learning-partner

# 安装依赖
pip3 install -r backend/requirements.txt
npm install --prefix frontend

# 启动后端API
python3 backend/app.py

# 启动前端
npm start --prefix frontend

# 或者使用快速启动脚本
./scripts/deploy_local.sh
```

**访问地址**：
- 后端API：http://localhost:8000
- 前端应用：http://localhost:3000

### 2. Docker部署

```bash
# 构建和启动
docker-compose build
docker-compose up -d

# 查看服务状态
docker-compose ps

# 停止服务
docker-compose down
```

**Docker服务**：
- 后端API：http://localhost:8000
- 前端应用：http://localhost:3000

### 3. Vercel前端 + Heroku后端（推荐）

#### **前端部署到Vercel**
```bash
# 在Vercel创建项目
vercel

# 配置环境变量
API_URL=<后端API地址>
```

#### **后端部署到Heroku**
```bash
# 创建Heroku应用
heroku create ai-learning-partner

# 配置环境变量
heroku config:set SECRET_KEY=production-secret-key
heroku config:set DATABASE_PATH=/app/database.sqlite

# 部署
git push heroku main
```

**注意**：Heroku不支持SQLite，需要改为PostgreSQL。

### 4. AWS部署

#### **后端部署到AWS Lambda**
```bash
# 创建Lambda函数
# 配置API Gateway
# 使用RDS PostgreSQL数据库
```

#### **前端部署到AWS S3**
```bash
# 创建S3存储桶
# 上传dist目录
# 配置CloudFront CDN
```

## 配置说明

### 后端配置

| 环境变量 | 说明 | 默认值 |
|---------|------|--------|
| SECRET_KEY | JWT密钥 | production-secret-key |
| DATABASE_PATH | 数据库路径 | ./database/database.sqlite |
| PORT | 端口号 | 8000 |

### 前端配置

| 环境变量 | 说明 | 默认值 |
|---------|------|--------|
| API_URL | 后端API地址 | http://localhost:8000 |

## 数据库迁移

### 从SQLite迁移到PostgreSQL

**步骤**：
1. 导出SQLite数据
2. 创建PostgreSQL数据库
3. 修改backend/config.py中的数据库配置
4. 创建新的requirements.txt包含PostgreSQL依赖

### 数据库配置示例

```python
# PostgreSQL配置
DATABASE_URL = "postgresql://user:password@localhost/dbname"
```

## 安全建议

1. **HTTPS配置**
   - 在生产环境中必须使用HTTPS
   - 可以使用Let's Encrypt免费证书

2. **密钥管理**
   - SECRET_KEY必须设置为强密码
   - 不要使用默认密钥

3. **数据库安全**
   - 定期备份数据库
   - 使用数据库迁移工具管理schema

4. **监控和日志**
   - 配置应用日志
   - 监控API响应时间和错误率

## 性能优化

1. **前端优化**
   - 使用CDN分发静态文件
   - 开启缓存策略

2. **后端优化**
   - 使用缓存中间件
   - 优化数据库查询
   - 使用异步处理

## 测试用户

**默认测试用户**：
- username: testuser
- password: testpassword
- email: test@example.com

**创建新用户**：
```bash
curl -X POST http://localhost:8000/api/users/register \
  -H "Content-Type: application/json" \
  -d '{"username": "newuser", "email": "newuser@example.com", "password": "password"}'
```

## API测试

**健康检查**：
```bash
curl http://localhost:8000/welcome
```

**用户登录**：
```bash
curl -X POST http://localhost:8000/api/users/login \
  -H "Content-Type: application/json" \
  -d '{"username": "testuser", "password": "testpassword"}'
```

**获取单词**：
```bash
curl http://localhost:8000/api/words/daily \
  -H "Authorization: Bearer <token>"
```

## 故障排除

### 常见问题

1. **端口占用**
   ```bash
   # 查看端口占用
   netstat -tlnp | grep :8000
   ```

2. **依赖安装失败**
   ```bash
   # 手动安装依赖
   pip3 install fastapi uvicorn python-jose passlib httpx sqlite3
   ```

3. **数据库文件不存在**
   ```bash
   # 初始化数据库
   python3 backend/init_db.py
   ```

### 日志查看

```bash
# 查看后端日志
python3 backend/app.py

# Docker日志
docker-compose logs backend
```

## 开发环境 vs 生产环境

| 项目 | 开发环境 | 生产环境 |
|------|----------|----------|
| 数据库 | SQLite | PostgreSQL |
| API密钥 | 开发密钥 | 生产密钥 |
| 端口 | 8000 | 443 (HTTPS) |
| 日志 | 开发日志 | 生产日志 |
| 监控 | 无 | 监控系统 |

## 备份策略

**数据库备份**：
```bash
# 备份SQLite数据库
cp database.sqlite backup.sqlite

# 备份PostgreSQL
pg_dump -U user dbname > backup.sql
```

**代码备份**：
```bash
git push origin main
```

## 部署检查清单

✅ **基本检查**：
- 所有依赖安装完成
- 数据库初始化完成
- API服务启动正常
- 前端构建完成

✅ **安全检查**：
- HTTPS配置完成
- 密钥设置完成
- 数据库安全策略

✅ **性能检查**：
- 响应时间监控
- 数据库查询优化
- 缓存配置完成

✅ **监控检查**：
- 日志系统配置
- 错误监控配置
- 用户行为监控

## 联系方式

如有部署问题，请联系：
- 技术支持邮箱：support@example.com
- 项目文档：<repository_url>/README.md
- 部署指南：<repository_url>/DEPLOYMENT_GUIDE.md