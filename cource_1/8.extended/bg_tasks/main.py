import time
from fastapi import FastAPI, BackgroundTasks

app = FastAPI()


def process_order(order_id: int):
    time.sleep(3)
    print(f"Order {order_id}")


@app.get("/order/{order_id}")
async def get_order(order_id: int, bg_tasks: BackgroundTasks):
    bg_tasks.add_task(process_order, order_id)
    return {"message": "Order processing started", "order_id": order_id}


def call_background_task():
    time.sleep(10)
    print(f"Background Task called!")


@app.get("/")
async def hello_world(background_tasks: BackgroundTasks):
    background_tasks.add_task(call_background_task)
    return {"message": "Hello World!"}
