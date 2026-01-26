# Docker 部署

## 快速开始

```bash
# 1. 配置环境变量
cp .env.example .env
# 编辑 .env 填写 API 密钥

# 2. 启动
docker-compose up -d

# 3. 查看日志
docker-compose logs -f

# 4. 停止
docker-compose down
```

## 访问

- 前端: http://localhost
- API 文档: http://localhost/api/docs

## 数据库

- 主机: localhost:3306
- 数据库: AIdata
- 用户: root
- 密码: root

## 常用命令

```bash
# 重启
docker-compose restart

# 查看状态
docker-compose ps

# 进入容器
docker-compose exec web bash

# 备份数据库
docker-compose exec mysql mysqldump -uroot -proot AIdata > backup.sql

# 导入数据库
docker-compose exec -T mysql mysql -uroot -proot AIdata < aidata.sql
```
