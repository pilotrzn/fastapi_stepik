import time
from fastapi import FastAPI, HTTPException
from fastapi_cache import FastAPICache
from fastapi_cache.backends.redis import RedisBackend
from pydantic import BaseModel
from redis import asyncio as aioredis
from contextlib import asynccontextmanager
from fastapi_cache.decorator import cache
from starlette.requests import Request


class Item(BaseModel):
    id: str
    name: str
    value: int


fake_database: dict[str, Item] = {}


def item_key_builder(
    func,
    namespace: str = "",
    request: Request | None = None,
    response=None,
    *args,
    **kwargs,
):
    """
    Генерирует предсказуемый ключ вида:
    fastapi-cache:items:item:<item_id>
    """

    prefix = FastAPICache.get_prefix()

    item_id = None
    if request is not None:
        item_id = request.path_params.get("item_id")

    if item_id is None:
        item_id = kwargs.get("item_id") or (args[0] if args else None)

    return f"{prefix}:{namespace}:item:{item_id}"


@asynccontextmanager
async def lifespan(app: FastAPI):
    print("Запуск приложения: Инициализация ресурсов...")

    redis = aioredis.from_url("redis://localhost:6379/0")

    try:
        await redis.ping()
        print("Успешное подключение к Redis!")
        FastAPICache.init(RedisBackend(redis), prefix="fastapi-cache")
    except Exception as e:
        print(f"Ошибка подключения к Redis: {e}")

    # Инициализация тестовых данных
    fake_database["item-1"] = Item(id="item-1", name="Продукт A", value=10)
    fake_database["item-2"] = Item(id="item-2", name="Продукт B", value=20)

    yield

    await redis.close()
    print("Redis соединение закрыто.")


app = FastAPI(lifespan=lifespan)


@app.get("/item/{item_id}", response_model=Item)
@cache(expire=60, namespace="items", key_builder=item_key_builder)
async def get_item(item_id: str):
    """
    Получает элемент из фейковой БД.
    Результат кэшируется на 60 секунд.
    """
    print(f"Медленный доступ к item '{item_id}'...")
    time.sleep(2)  # имитация долгого запроса
    item = fake_database.get(item_id)

    if not item:
        raise HTTPException(status_code=404, detail="Item not found")

    return item


@app.post("/item", response_model=Item, status_code=201)
async def create_item(item: Item):
    if item.id in fake_database:
        raise HTTPException(status_code=409, detail="Item already exists")

    fake_database[item.id] = item
    print(f"Создан item '{item.id}'")

    # Инвалидация кэша конкретного item
    key = f"fastapi-cache:items:item:{item.id}"
    await FastAPICache.clear(namespace="items", key=key)
    print(f"Кэш для '{item.id}' очищен")

    return item


@app.put("/item/{item_id}", response_model=Item)
async def update_item(item_id: str, item: Item):
    if item_id not in fake_database:
        raise HTTPException(status_code=404, detail="Item not found")

    fake_database[item_id] = item
    print(f"Обновлён item '{item_id}'")

    key = f"fastapi-cache:items:item:{item_id}"
    await FastAPICache.clear(namespace="items", key=key)
    print(f"Кэш для '{item_id}' инвалидирован")

    return item


@app.delete("/item/{item_id}", status_code=204)
async def delete_item(item_id: str):
    if item_id not in fake_database:
        raise HTTPException(status_code=404, detail="Item not found")

    del fake_database[item_id]
    print(f"Удалён item '{item_id}'")

    key = f"fastapi-cache:items:item:{item_id}"
    await FastAPICache.clear(namespace="items", key=key)
    print(f"Кэш для '{item_id}' очищен")

    return {}
