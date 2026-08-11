import os
from contextlib import asynccontextmanager
from fastapi import FastAPI


@asynccontextmanager
async def lifespan(app: FastAPI):
    with open("temp.txt", "w", encoding="utf-8") as f:
        f.write("Hello, FastAPI!")
    print("Temporary file created")
    yield
    if os.path.exists("temp.txt"):
        os.remove("temp.txt")
        print("Temporary file deleted")


app = FastAPI(lifespan=lifespan)


# Опциональный эндпоинт для проверки
@app.get("/")
async def root():
    return {"message": "Check temp.txt in the current directory"}
