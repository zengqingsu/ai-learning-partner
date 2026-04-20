# Dockerfile for AI Learning Partner MVP

FROM python:3.11-slim AS backend

WORKDIR /app

# 安装后端依赖
COPY backend/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 复制后端代码
COPY backend/ .
COPY database/ .
COPY database.sqlite .

# 创建数据库目录
RUN mkdir -p /data && cp database.sqlite /data/database.sqlite

# 设置环境变量
ENV DATABASE_PATH=/data/database.sqlite
ENV SECRET_KEY=your-production-secret-key
ENV PORT=8000

# 运行后端
CMD ["python", "app.py"]

FROM node:18-alpine AS frontend

WORKDIR /app

# 安装前端依赖
COPY frontend/package.json frontend/package-lock.json ./
RUN npm install

# 复制前端代码
COPY frontend/ .

# 构建前端
RUN npm run build

# 设置环境变量
ENV NODE_ENV=production

# 运行前端开发服务器（生产环境应该使用静态文件服务）
CMD ["npm", "start"]

# 最终镜像
FROM alpine:latest AS production

# 安装必要的工具
RUN apk add --no-cache python3 nodejs curl

WORKDIR /app

# 复制后端
COPY --from=backend /app /app/backend
COPY --from=backend /data/database.sqlite /app/database/database.sqlite

# 复制前端构建文件
COPY --from=frontend /app/dist /app/frontend/dist

# 安装Python依赖
RUN pip3 install fastapi uvicorn python-jose passlib httpx sqlite3

# 启动脚本
RUN echo "#!/bin/sh\n\
python3 /app/backend/app.py &\n\
cd /app/frontend && npm start\n\
" > /app/start.sh && chmod +x /app/start.sh

CMD ["/app/start.sh"]