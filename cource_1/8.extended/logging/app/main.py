from fastapi import FastAPI, Path, Request
from fastapi.middleware.cors import CORSMiddleware
from loguru import logger

logger.add(
    "requests.log",
    level="INFO",
    format="{time} | {level} | {message}",
)

app = FastAPI(title="Greeting API with Loguru")

origins = [
    "http://localhost:8000",
    "https://mysite.com",
    "null",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["GET"],
    allow_headers=["Content-Type"],
)


def log_user_greeting(username: str) -> None:
    logger.debug(f"Greeted user: {username}")


@app.get("/greet/{username}")
async def greet_user(
    request: Request, username: str = Path(..., description="Имя пользователя")
):
    logger.info(f"Received {request.method} request to /greet/{username}")
    log_user_greeting(username)
    return {"greeting": f"Hello, {username}!"}
