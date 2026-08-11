from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import Literal


# Наш класс настроек для приложения
class Settings(BaseSettings):
    # Имя приложения - по умолчанию "MyApp"
    app_name: str = "MyApp"
    # Режим работы: "development", "testing" или "production"
    environment: Literal["development", "testing", "production"] = "development"
    # URL для подключения к базе данных
    database_url: str = "sqlite:///./local.db"
    # Секретный ключ для различных операций
    secret_key: str = "super_insecure_default_key"

    model_config = SettingsConfigDict(
        env_file=".env",  # Pydantic будет искать файл .env
        env_file_encoding="utf-8",  # Указываем кодировку файла
    )
