from fastapi import FastAPI
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    my_app_name: str = "Simple App"
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
    )


cfg = Settings()

app = FastAPI()


@app.get("/name")
async def get_app_name():
    return {
        "my_app_name": cfg.my_app_name,
        }
