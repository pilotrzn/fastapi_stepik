import logging
from contextlib import asynccontextmanager
from fastapi import FastAPI

logger = logging.getLogger(__name__)  # Получаем логгер


@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("Application is starting...")
    try:
        logger.info("Ресурсы приложения успешно инициализированы.")
        yield
    except Exception as e:
        logger.error(f"Ошибка при запуске приложения: {e}", exc_info=True)
        raise
    finally:
        logger.info("Application is shutting down...")


app = FastAPI(lifespan=lifespan)
