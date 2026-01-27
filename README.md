# AI-IDEological

AI驱动的意识形态教育平台 - 基于 FastAPI + Vue3 的智能课程管理系统

## 项目简介

AI-IDEological 是一个现代化的意识形态教育管理平台，集成了AI生成内容(AIGC)能力，支持课程管理、知识点组织、教学资源上传和智能推荐等功能。

### 主要特性

- **课程管理**: 完整的课程、章节、知识点三级结构
- **AI集成**: 支持 DeepSeek 和 Moonshot(Kimi) AI 模型
- **资源管理**: 支持多种教学资源格式(PPT、Word、PDF等)
- **权限系统**: 基于角色的访问控制(RBAC)
- **审计日志**: 完整的操作日志记录
- **现代化前端**: Vue3 + Naive UI + UnoCSS

## 技术栈

### 后端
- **框架**: FastAPI 0.111.0
- **ORM**: Tortoise ORM 0.23.0
- **数据库**: MySQL 8.0
- **认证**: JWT (PyJWT)
- **密码加密**: Argon2
- **文档处理**: python-docx, python-pptx, pdfplumber
- **AI集成**: DeepSeek API, Moonshot API

### 前端
- **框架**: Vue 3.3.4
- **UI库**: Naive UI 2.34.4
- **路由**: Vue Router 4.2.4
- **状态管理**: Pinia 2.1.6
- **构建工具**: Vite
- **样式**: UnoCSS, Sass
- **Markdown渲染**: markdown-it + katex
- **PDF预览**: pdfjs-dist
- **文档预览**: docx-preview

### 部署
- **容器化**: Docker + Docker Compose
- **Web服务器**: Nginx
- **Python包管理**: UV

## 开发环境配置

### 环境要求

- **Python**: >= 3.11
- **Node.js**: >= 18
- **MySQL**: >= 8.0
- **pnpm**: 最新版本
- **Docker** (可选): 用于容器化部署

### 1. 克隆项目

```bash
git clone <repository-url>
cd AI-IDEological
```

### 2. 后端配置

#### 2.1 创建虚拟环境

```bash
# 使用 Python venv
python -m venv venv

# Windows
.\venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

#### 2.2 安装依赖

```bash
# 使用 pip
pip install -r requirements.txt

# 或使用 uv (推荐，更快)
pip install uv
uv pip install -r requirements.txt
```

#### 2.3 配置数据库

1. 创建 MySQL 数据库：

```sql
CREATE DATABASE AIdata CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

2. 导入初始数据（可选）：

```bash
mysql -u root -p AIdata < aidata.sql
```

#### 2.4 配置环境变量

创建 `.env` 文件（参考 `.env.example`）：

```bash
# 数据库配置
DB_HOST=localhost
DB_PORT=3306
DB_USER=root
DB_PASSWORD=your_password
DB_NAME=AIdata

# AIGC API 配置
DEEPSEEK_API_KEY=your-deepseek-api-key
DEEPSEEK_API_BASE=https://api.deepseek.com

MOONSHOT_API_KEY=your-moonshot-api-key
MOONSHOT_API_BASE=https://api.moonshot.cn/v1

# AIGC 提供商: deepseek 或 kimi
AIGC_PROVIDER=deepseek
AIGC_MODEL=deepseek-chat
AIGC_TIMEOUT=60000
```

#### 2.5 数据库迁移

```bash
# 初始化数据库
aerich init-db

# 或者如果已有迁移文件
aerich upgrade
```

### 3. 前端配置

#### 3.1 安装 pnpm

```bash
npm install -g pnpm
```

#### 3.2 安装依赖

```bash
cd web
pnpm install
```

#### 3.3 配置前端环境

根据需要修改 `web/.env` 或相关配置文件。

### 4. 开发运行

#### 4.1 启动后端服务

```bash
# 在项目根目录
python run.py
```

后端服务将在 `http://localhost:9999` 运行

#### 4.2 启动前端开发服务器

```bash
cd web
pnpm dev
```

前端开发服务器将在 `http://localhost:5173` 运行（默认）

### 5. 访问应用

- **前端**: http://localhost:5173
- **后端API文档**: http://localhost:9999/docs
- **ReDoc文档**: http://localhost:9999/redoc

## 生产环境部署

### 方式一：Docker Compose 部署（推荐）

#### 1. 配置环境变量

创建 `.env` 文件并配置所需的环境变量（参考上面的开发环境配置）。

#### 2. 启动服务

```bash
# 构建并启动所有服务
docker-compose up -d

# 查看日志
docker-compose logs -f

# 停止服务
docker-compose down
```

#### 3. 服务说明

- **MySQL**: 端口 3306，数据持久化到 Docker volume
- **Web应用**: 端口 80，包含前端和后端服务

#### 4. 数据初始化

首次启动时，MySQL 会自动执行 `aidata.sql` 中的初始化脚本。

### 方式二：手动部署

#### 1. 构建前端

```bash
cd web
pnpm install
pnpm build
```

构建产物在 `web/dist` 目录。

#### 2. 配置 Nginx

将前端构建产物部署到 Nginx：

```nginx
server {
    listen 80;
    server_name your-domain.com;
    
    # 前端静态文件
    location / {
        root /path/to/web/dist;
        try_files $uri $uri/ /index.html;
    }
    
    # 后端 API 代理
    location /api {
        proxy_pass http://127.0.0.1:9999;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
    }
    
    # 文件上传
    location /uploads {
        alias /path/to/uploads;
    }
}
```

#### 3. 启动后端服务

```bash
# 使用 uvicorn
uvicorn app:app --host 0.0.0.0 --port 9999 --workers 4

# 或使用 gunicorn
gunicorn app:app -w 4 -k uvicorn.workers.UvicornWorker -b 0.0.0.0:9999
```

#### 4. 配置系统服务

创建 systemd 服务文件 `/etc/systemd/system/ai-ideological.service`:

```ini
[Unit]
Description=AI-IDEological Backend Service
After=network.target

[Service]
Type=simple
User=www-data
WorkingDirectory=/path/to/AI-IDEological
Environment="PATH=/path/to/venv/bin"
ExecStart=/path/to/venv/bin/uvicorn app:app --host 0.0.0.0 --port 9999
Restart=always

[Install]
WantedBy=multi-user.target
```

启动服务：

```bash
sudo systemctl daemon-reload
sudo systemctl enable ai-ideological
sudo systemctl start ai-ideological
```

## 配置说明

### 核心配置文件

- **app/settings/config.py**: 后端主配置
  - 数据库连接
  - JWT 配置
  - AIGC API 配置
  - CORS 设置

- **docker-compose.yml**: Docker 部署配置
  - MySQL 服务配置
  - Web 服务配置
  - 卷挂载和环境变量

- **web/vite.config.js**: 前端构建配置
  - 代理设置
  - 插件配置
  - 构建优化

### 数据库配置

支持通过环境变量配置数据库连接：

```bash
DATABASE_URL=mysql://user:password@host:port/database
# 或分别配置
DB_HOST=localhost
DB_PORT=3306
DB_USER=root
DB_PASSWORD=password
DB_NAME=AIdata
```

### AIGC 配置

支持两种 AI 提供商：

1. **DeepSeek**:
   ```bash
   AIGC_PROVIDER=deepseek
   AIGC_MODEL=deepseek-chat
   DEEPSEEK_API_KEY=your-api-key
   ```

2. **Moonshot (Kimi)**:
   ```bash
   AIGC_PROVIDER=kimi
   AIGC_MODEL=moonshot-v1-8k
   MOONSHOT_API_KEY=your-api-key
   ```

## 项目结构

```
AI-IDEological/
├── app/                          # 后端应用
│   ├── api/                      # API 路由
│   │   └── v1/                   # API v1 版本
│   │       ├── aigc/             # AI 生成内容
│   │       ├── courses/          # 课程管理
│   │       ├── users/            # 用户管理
│   │       └── ...
│   ├── core/                     # 核心功能
│   │   ├── aigc/                 # AI 客户端
│   │   ├── init_app.py           # 应用初始化
│   │   └── middlewares.py        # 中间件
│   ├── models/                   # 数据模型
│   ├── schemas/                  # Pydantic 模式
│   ├── services/                 # 业务逻辑
│   ├── settings/                 # 配置文件
│   └── utils/                    # 工具函数
├── web/                          # 前端应用
│   ├── src/
│   │   ├── api/                  # API 调用
│   │   ├── components/           # Vue 组件
│   │   ├── views/                # 页面视图
│   │   ├── router/               # 路由配置
│   │   └── store/                # 状态管理
│   ├── build/                    # 构建配置
│   └── public/                   # 静态资源
├── migrations/                   # 数据库迁移
├── uploads/                      # 上传文件存储
│   └── teaching_resources/       # 教学资源
├── deploy/                       # 部署脚本
│   ├── entrypoint.sh             # Docker 入口脚本
│   └── web.conf                  # Nginx 配置
├── docker-compose.yml            # Docker Compose 配置
├── Dockerfile                    # Docker 镜像定义
├── pyproject.toml                # Python 项目配置
├── requirements.txt              # Python 依赖
├── run.py                        # 开发运行脚本
└── README.md                     # 项目文档
```

## 开发工具

### Makefile 命令

项目包含 Makefile 用于常见开发任务：

```bash
make help           # 显示帮助信息
make format         # 格式化代码
make lint           # 代码检查
make test           # 运行测试
```

### 代码格式化

使用 Black 和 isort：

```bash
black app/
isort app/
```

前端使用 ESLint 和 Prettier：

```bash
cd web
pnpm lint           # 检查
pnpm lint:fix       # 修复
pnpm prettier       # 格式化
```

## API 文档

启动后端服务后，访问：

- **Swagger UI**: http://localhost:9999/docs
- **ReDoc**: http://localhost:9999/redoc

主要 API 端点：

- `/api/v1/auth/login` - 用户登录
- `/api/v1/courses` - 课程管理
- `/api/v1/aigc/generate` - AI 内容生成
- `/api/v1/users` - 用户管理
- `/api/v1/roles` - 角色管理

## 测试

### 后端测试

```bash
pytest
```

### 前端测试

```bash
cd web
pnpm test           # 运行测试
pnpm test:watch     # 监视模式
pnpm test:ui        # UI 模式
```

## 故障排查

### 常见问题

1. **数据库连接失败**
   - 检查 MySQL 服务是否运行
   - 验证 `.env` 中的数据库配置
   - 确认数据库已创建

2. **AI API 调用失败**
   - 验证 API Key 是否正确
   - 检查网络连接
   - 确认 API 配额是否充足

3. **前端代理错误**
   - 检查后端服务是否运行
   - 查看 `vite.config.js` 中的代理配置

4. **文件上传失败**
   - 确认 `uploads/` 目录存在且有写权限
   - 检查文件大小限制

### 日志查看

- **后端日志**: `app/logs/`
- **Docker 日志**: `docker-compose logs -f`
- **Nginx 日志**: `/var/log/nginx/`

## 贡献指南

欢迎贡献代码！请遵循以下步骤：

1. Fork 项目
2. 创建特性分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 开启 Pull Request

## 许可证

本项目采用 [LICENSE](LICENSE) 许可证。

## 作者

- **mizhexiaoxiao** - mizhexiaoxiao@gmail.com

## 致谢

基于 [vue-fastapi-admin](https://github.com/mizhexiaoxiao/vue-fastapi-admin) 项目开发。

## 支持

如有问题，请：

1. 查看 [文档](docs/)
2. 搜索 [Issues](../../issues)
3. 创建新的 Issue

---

**注意**: 请妥善保管 API Keys 和数据库密码，不要提交到版本控制系统。
