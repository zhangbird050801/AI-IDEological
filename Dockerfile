# Stage 1: Build frontend
FROM docker.m.daocloud.io/library/node:18-alpine AS web

WORKDIR /opt/vue-fastapi-admin
COPY /web ./web

# 安装 pnpm 并构建
RUN npm install -g pnpm --registry=https://registry.npmmirror.com && \
    cd /opt/vue-fastapi-admin/web && \
    pnpm install --registry=https://registry.npmmirror.com && \
    pnpm run build


# Stage 2: Build backend with uv
FROM ghcr.io/astral-sh/uv:python3.11-bookworm-slim

WORKDIR /opt/vue-fastapi-admin

# Install system dependencies
RUN --mount=type=cache,target=/var/cache/apt,sharing=locked,id=core-apt \
    --mount=type=cache,target=/var/lib/apt,sharing=locked,id=core-apt \
    sed -i "s@http://.*.debian.org@http://mirrors.ustc.edu.cn@g" /etc/apt/sources.list.d/debian.sources \
    && rm -f /etc/apt/apt.conf.d/docker-clean \
    && ln -sf /usr/share/zoneinfo/Asia/Shanghai /etc/localtime \
    && echo "Asia/Shanghai" > /etc/timezone \
    && apt-get update \
    && apt-get install -y --no-install-recommends \
        gcc \
        g++ \
        python3-dev \
        bash \
        nginx \
        curl \
        netcat-openbsd \
        default-libmysqlclient-dev \
        pkg-config \
    && apt-get clean \
    && rm -rf /var/lib/apt/lists/*

# Copy project files
COPY pyproject.toml uv.lock ./
COPY app ./app
COPY migrations ./migrations
COPY run.py ./
COPY deploy/entrypoint.sh ./

# Create necessary directories
RUN mkdir -p uploads/teaching_resources app/logs

# Install Python dependencies using uv
RUN --mount=type=cache,target=/root/.cache/uv \
    uv sync --frozen --no-dev

# Copy frontend build
COPY --from=web /opt/vue-fastapi-admin/web/dist /opt/vue-fastapi-admin/web/dist

# Configure nginx
ADD /deploy/web.conf /etc/nginx/sites-available/web.conf
RUN rm -f /etc/nginx/sites-enabled/default \
    && ln -s /etc/nginx/sites-available/web.conf /etc/nginx/sites-enabled/

# Set environment
ENV LANG=zh_CN.UTF-8
ENV PATH="/opt/vue-fastapi-admin/.venv/bin:$PATH"

EXPOSE 80

ENTRYPOINT [ "sh", "entrypoint.sh" ]