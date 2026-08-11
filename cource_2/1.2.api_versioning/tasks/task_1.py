from fastapi import FastAPI, APIRouter, HTTPException

app = FastAPI()

router_v1 = APIRouter(prefix="/v1", tags=["v1 Tasks"])


@router_v1.get("/tasks")
async def get_tasks_v1():
    return "Tasks in v1: Task 1, Task 2"


@router_v1.get("/tasks/{task_id}")
async def get_task_v1(task_id: int):
    return f"Task {task_id} in v1"


router_v2 = APIRouter(prefix="/v2", tags=["v2 Tasks"])


@router_v2.get("/tasks")
async def get_tasks_v2():
    return "Tasks in v2: Task 1 (open), Task 2 (closed)"


@router_v2.get("/tasks/{task_id}")
async def get_task_v2(task_id: int):
    if task_id <= 0:
        raise HTTPException(status_code=400, detail="Invalid task ID")
    return f"Task {task_id} in v2 with status: open"


@router_v2.get("/tasks/count")
async def get_tasks_count_v2():
    return "Total tasks in v2: 2"


app.include_router(router_v1, prefix="/api")
app.include_router(router_v2, prefix="/api")
