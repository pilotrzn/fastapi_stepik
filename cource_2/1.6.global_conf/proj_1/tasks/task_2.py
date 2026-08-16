from functools import lru_cache

from fastapi import Depends, FastAPI
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    my_app_name: str = "Simple App"
    secret_key: str = "defaul_secret"
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
    )


@lru_cache
def get_settings() -> Settings:
    return Settings()


cfg = Settings()

app = FastAPI()


@app.get("/secret")
async def get_secret(settings: Settings = Depends(get_settings)):
    return {
        "secret_key_snippet": settings.secret_key[:4]
        + "...",
    }
