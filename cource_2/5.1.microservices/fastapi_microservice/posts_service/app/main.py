from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.api.routers import posts
from app.core.database import create_db_and_tables
from app.core.rabbitmq import category_validator_instance


@asynccontextmanager
async def lifespan(app: FastAPI):
    print("Приложение запускается. Создаем базу данных...")
    await create_db_and_tables()
    await category_validator_instance.connect()  # Подключаемся к RabbitMQ
    print("База данных инициализирована.")
    yield
    print("Приложение постов завершает работу. Закрываем соединение с RabbitMQ...")
    await category_validator_instance.close()  # Закрываем соединение
    print("Приложение завершает работу.")


app = FastAPI(title="Сервис для постов", lifespan=lifespan)

app.include_router(posts.router)


@app.get("/")
async def root():
    """Корневой эндпоинт."""
    return {"message": "Это проект из курса 'Продвинутый FastAPI для продолжающих'"}
