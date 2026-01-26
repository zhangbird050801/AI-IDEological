import os
import typing

from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    VERSION: str = "0.1.0"
    APP_TITLE: str = "AI-IDEological"
    PROJECT_NAME: str = "AI-IDEological"
    APP_DESCRIPTION: str = "Description"

    CORS_ORIGINS: typing.List = ["*"]
    CORS_ALLOW_CREDENTIALS: bool = True
    CORS_ALLOW_METHODS: typing.List = ["*"]
    CORS_ALLOW_HEADERS: typing.List = ["*"]

    DEBUG: bool = True

    PROJECT_ROOT: str = os.path.abspath(os.path.join(os.path.dirname(__file__), os.pardir))
    BASE_DIR: str = os.path.abspath(os.path.join(PROJECT_ROOT, os.pardir))
    LOGS_ROOT: str = os.path.join(BASE_DIR, "app/logs")
    SECRET_KEY: str = "3488a63e1765035d386f05409663f55c83bfae3b3c61a932744b20ad14244dcf"  # openssl rand -hex 32
    JWT_ALGORITHM: str = "HS256"
    JWT_ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24 * 7  # 7 day
    # Database URL - 可以通过环境变量 DATABASE_URL 覆盖
    DATABASE_URL: str = "mysql://root:root@localhost:3306/AIdata"

    # Database configuration - 从环境变量读取
    DB_HOST: str = "localhost"
    DB_PORT: int = 3306
    DB_USER: str = "root"
    DB_PASSWORD: str = "root"
    DB_NAME: str = "AIdata"

    @property
    def TORTOISE_ORM(self) -> dict:
        """动态生成 Tortoise ORM 配置"""
        return {
            "connections": {
                "default": {
                    "engine": "tortoise.backends.mysql",
                    "credentials": {
                        "host": self.DB_HOST,
                        "port": self.DB_PORT,
                        "user": self.DB_USER,
                        "password": self.DB_PASSWORD,
                        "database": self.DB_NAME,
                    },
                },
            },
            "apps": {
                "models": {
                    "models": ["app.models", "aerich.models"],
                    "default_connection": "default",
                },
            },
            "use_tz": False,
            "timezone": "Asia/Shanghai",
        }

    DATETIME_FORMAT: str = "%Y-%m-%d %H:%M:%S"

    # AIGC configuration (read from .env)
    DEEPSEEK_API_KEY: str | None = None
    DEEPSEEK_API_BASE: str = "https://api.deepseek.com"
    MOONSHOT_API_KEY: str | None = None
    MOONSHOT_API_BASE: str = "https://api.moonshot.cn/v1"
    AIGC_PROVIDER: str = "deepseek"
    AIGC_MODEL: str = "deepseek-chat"
    AIGC_TIMEOUT: str | int = 60000

    # Ensure pydantic reads the project's .env file (project root)
    # BASE_DIR was defined above as the project root directory
    model_config = {
        "env_file": os.path.join(BASE_DIR, ".env"),
        "env_file_encoding": "utf-8",
    }

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        # 如果设置了 DATABASE_URL，解析它来更新数据库配置
        if self.DATABASE_URL and self.DATABASE_URL != "mysql://root:root@localhost:3306/AIdata":
            self._parse_database_url()

    def _parse_database_url(self):
        """从 DATABASE_URL 解析数据库配置"""
        try:
            # 格式: mysql://user:password@host:port/database
            url = self.DATABASE_URL
            if url.startswith("mysql://"):
                url = url[8:]  # 移除 mysql://
                if "@" in url:
                    auth, location = url.split("@", 1)
                    if ":" in auth:
                        self.DB_USER, self.DB_PASSWORD = auth.split(":", 1)
                    if "/" in location:
                        host_port, self.DB_NAME = location.split("/", 1)
                        if ":" in host_port:
                            self.DB_HOST, port_str = host_port.split(":", 1)
                            self.DB_PORT = int(port_str)
                        else:
                            self.DB_HOST = host_port
        except Exception as e:
            print(f"Warning: Failed to parse DATABASE_URL: {e}")


settings = Settings()

# 为了向后兼容，保留 TORTOISE_ORM 作为模块级变量
TORTOISE_ORM = settings.TORTOISE_ORM
