import os
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    DATABASE_URL: str = os.getenv(
        "DATABASE_URL",
        "postgresql+asyncpg://postgres:postgres@localhost:5432/personal_site"
    )
    APP_NAME: str = "Personal Site"
    DEBUG: bool = True


settings = Settings()
