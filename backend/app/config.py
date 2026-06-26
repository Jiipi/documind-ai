"""Application configuration loaded from environment variables."""

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Global application settings, populated from .env or environment."""

    # ── App ────────────────────────────────────
    APP_NAME: str = "DocuMind"
    APP_ENV: str = "development"
    DEBUG: bool = False
    API_V1_PREFIX: str = "/api/v1"

    # ── Database ───────────────────────────────
    DATABASE_URL: str = "postgresql+asyncpg://documind:documind@localhost:5432/documind"
    DB_POOL_SIZE: int = 10
    DB_MAX_OVERFLOW: int = 20

    # ── Redis ──────────────────────────────────
    REDIS_URL: str = "redis://localhost:6379/0"

    # ── MinIO / S3 ─────────────────────────────
    MINIO_ENDPOINT: str = "localhost:9000"
    MINIO_ACCESS_KEY: str = "documind_access"
    MINIO_SECRET_KEY: str = "documind_secret"
    MINIO_SECURE: bool = False
    MINIO_BUCKET_ORIGINALS: str = "originals"
    MINIO_BUCKET_DERIVATIVES: str = "derivatives"

    # ── Auth ───────────────────────────────────
    JWT_SECRET: str = "change-me-in-production"
    JWT_ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    REFRESH_TOKEN_EXPIRE_DAYS: int = 7

    # ── AI Providers ──────────────────────────
    OPENAI_API_KEY: str | None = None
    GEMINI_API_KEY: str | None = None
    OLLAMA_BASE_URL: str | None = None

    # ── OCR ────────────────────────────────────
    DEFAULT_OCR_LANGUAGE: str = "vie+eng"

    # ── Notifications ─────────────────────────
    SMTP_HOST: str | None = None
    SMTP_PORT: int = 587
    SMTP_USER: str | None = None
    SMTP_PASSWORD: str | None = None
    TELEGRAM_BOT_TOKEN: str | None = None

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=True,
    )


settings = Settings()
