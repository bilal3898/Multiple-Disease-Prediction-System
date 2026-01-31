"""
Application Settings
--------------------
Central configuration for FastAPI application
"""

#from pydantic import BaseSettings
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    # ======================
    # APP INFO
    # ======================
    APP_NAME: str = "Multiple Disease Prediction API"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = True

    # ======================
    # SERVER
    # ======================
    HOST: str = "0.0.0.0"
    PORT: int = 8000

    # ======================
    # CORS
    # ======================
    CORS_ORIGINS: list[str] = ["*"]  # restrict in production

    # ======================
    # ENVIRONMENT
    # ======================
    ENVIRONMENT: str = "development"  # development | staging | production

    # ======================
    # DATABASE
    # ======================
    DB_HOST: str = "localhost"
    DB_PORT: int = 5432
    DB_NAME: str = "disease_prediction_db"
    DB_USER: str = "postgres"
    DB_PASSWORD: str = "bilal@3132"
    DB_POOL_SIZE: int = 20  # Connection pool size
    DB_MAX_OVERFLOW: int = 40  # Max overflow connections
    DB_POOL_TIMEOUT: int = 30  # Connection timeout in seconds

    # ======================
    # DATABASE URL (computed property)
    # ======================
    @property
    def DATABASE_URL(self) -> str:
        """Generate PostgreSQL connection URL"""
        return f"postgresql://{self.DB_USER}:{self.DB_PASSWORD}@{self.DB_HOST}:{self.DB_PORT}/{self.DB_NAME}"

    @property
    def DATABASE_URL_ASYNC(self) -> str:
        """Generate async PostgreSQL connection URL"""
        return f"postgresql+asyncpg://{self.DB_USER}:{self.DB_PASSWORD}@{self.DB_HOST}:{self.DB_PORT}/{self.DB_NAME}"

    # ======================
    # EMAIL CONFIGURATION
    # ======================
    SMTP_HOST: str = "smtp.gmail.com"
    SMTP_PORT: int = 587
    SMTP_USER: str = "bilalpasha607@gmail.com"
    SMTP_PASSWORD: str = "zeeb gqvq iqim uqzs"
    CONTACT_EMAIL: str = "bilalpasha607@gmail.com"
    FROM_EMAIL: str = "bilalpasha607@gmail.com"

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


# Singleton settings object
settings = Settings()