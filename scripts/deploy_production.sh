#!/bin/bash

echo "=== AI Learning Partner MVP 生产部署 ==="

echo "请选择部署方式："
echo "1. Docker部署"
echo "2. Vercel前端 + Heroku后端"
echo "3. AWS部署"
echo "4. 手动部署"

read -p "请输入选择 (1-4): " choice

case $choice in
    1)
        echo "=== Docker部署 ==="
        echo "安装Docker依赖..."
        docker-compose build
        docker-compose up -d
        echo "✓ Docker部署完成"
        echo "后端: http://localhost:8000"
        echo "前端: http://localhost:3000"
        ;;
    2)
        echo "=== Vercel + Heroku部署 ==="
        
        echo "1. 前端部署到Vercel"
        echo "步骤："
        echo "   a. 将frontend目录上传到GitHub"
        echo "   b. 在Vercel中导入项目"
        echo "   c. 配置环境变量：API_URL=后端地址"
        
        echo "2. 后端部署到Heroku"
        echo "步骤："
        echo "   a. 创建Heroku应用"
        echo "   b. 推送backend目录"
        echo "   c. 配置环境变量："
        echo "      - SECRET_KEY=生产密钥"
        echo "      - DATABASE_PATH=数据库路径"
        
        echo "注意：Heroku不支持SQLite，需要改用PostgreSQL"
        ;;
    3)
        echo "=== AWS部署 ==="
        echo "1. 后端部署到AWS Lambda"
        echo "步骤："
        echo "   a. 创建Lambda函数"
        echo "   b. 配置API Gateway"
        echo "   c. 使用RDS PostgreSQL数据库"
        
        echo "2. 前端部署到AWS S3"
        echo "步骤："
        echo "   a. 创建S3存储桶"
        echo "   b. 上传前端构建文件"
        echo "   c. 配置CloudFront CDN"
        ;;
    4)
        echo "=== 手动部署 ==="
        echo "1. 后端部署："
        echo "   - 使用nginx反向代理"
        echo "   - 配置SSL证书"
        echo "   - 设置日志监控"
        
        echo "2. 前端部署："
        echo "   - 使用静态文件服务器"
        echo "   - 配置反向代理"
        echo "   - 设置CDN缓存"
        ;;
    *)
        echo "无效选择"
        ;;
esac

echo ""
echo "=== 部署配置 ==="
echo ""
echo "后端配置："
echo "SECRET_KEY=your-production-secret-key"
echo "DATABASE_PATH=/path/to/database.sqlite"
echo "PORT=8000"
echo ""
echo "前端配置："
echo "API_URL=http://your-backend-url"
echo ""
echo "=== 注意事项 ==="
echo "1. 生产环境建议使用PostgreSQL"
echo "2. 设置环境变量保护敏感信息"
echo "3. 配置SSL/TLS证书"
echo "4. 设置日志监控"
echo "5. 配置备份策略"