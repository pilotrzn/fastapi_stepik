from fastapi import FastAPI, APIRouter, HTTPException


app = FastAPI(title="Nested Users API", prefix="/")

# фейковые данные
_users = [
    {"id": 1, "name": "Alice"},
    {"id": 2, "name": "Bob"},
]


@app.get("/")
def app_root():
    return {"message": "Hello from root!"}


users_router = APIRouter(prefix="/users", tags=["users"])


@users_router.get("")
async def get_users():
    return _users


@users_router.get("/{user_id}")
async def get_user(user_id: int):
    user = next((u for u in _users if u["id"] == user_id), None)
    if user is None:
        raise HTTPException(status_code=404, detail="User not found")
    return user


# 2. Промежуточный роутер root_router (без префикса)
root_router = APIRouter()


@root_router.get("/")
async def root_message():
    return {"message": "Welcome to the API"}


# Включаем users_router в root_router (вложенность)
root_router.include_router(users_router)

# Подключаем root_router к app с префиксом "/api"
app.include_router(root_router, prefix="/api")
