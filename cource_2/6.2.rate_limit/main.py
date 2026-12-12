from fastapi import FastAPI, Request
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded

# 1. Создаем объект Limiter
# get_remote_address - функция, которая получает IP-адрес клиента
limiter = Limiter(key_func=get_remote_address)

app = FastAPI()

# 2. Устанавливаем обработчик исключений для превышения лимита
app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)


# 3. Применяем декоратор к нужному эндпоинту
@app.get("/home")
@limiter.limit("5/minute")  # Не более 5 запросов в минуту с одного IP
async def homepage(request: Request):
    return {"message": "Добро пожаловать на главную страницу!"}


@app.get("/profile")
@limiter.limit("10/hour")  # Более мягкий лимит для другой страницы
async def profile_page(request: Request):
    return {"message": "Это ваш профиль."}


@app.get("/unlimited")
async def unlimited_page(request: Request):
    return {"message": "Эта страница без ограничений."}
