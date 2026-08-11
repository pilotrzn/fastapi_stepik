import time
from contextlib import asynccontextmanager
from fastapi import FastAPI


@asynccontextmanager
async def lifespan(app: FastAPI):
    app.state.start_time = time.time()
    print("Application is starting...")
    yield
    duration = time.time() - app.state.start_time
    print(f"Application ran for {duration:.2f} seconds")


app = FastAPI(lifespan=lifespan)
