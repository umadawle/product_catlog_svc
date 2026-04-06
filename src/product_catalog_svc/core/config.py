from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    APP_NAME: str = "product_catalog_svc"
    APP_ENV: str = "development"
    DEBUG: bool = True

    DATABASE_URL: str = "sqlite+aiosqlite:///./product_catalog.db"

    SECRET_KEY: str = "change-me-in-production"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30

    class Config:
        env_file = ".env.local"
        extra = "ignore"


settings = Settings()
