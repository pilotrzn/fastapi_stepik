from fastapi import APIRouter, HTTPException, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession
from database import get_async_db
from app.schemas.task import TaskUpdate, TaskSchema
from app.models.task import TaskModel
from app.models.project import ProjectModel
from sqlalchemy import select, update

router = APIRouter()


@router.put("/{task_id}", response_model=TaskSchema, status_code=status.HTTP_200_OK)
async def update_task(
    task_id: int, task: TaskUpdate, db: AsyncSession = Depends(get_async_db)
):
    db_task_result = await db.scalars(
        select(TaskModel).where(TaskModel.id == task_id, TaskModel.is_active == True)
    )
    db_task = db_task_result.first()
    if not db_task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found or inactive",
        )

    db_project_result = await db.scalars(
        select(ProjectModel).where(
            ProjectModel.id == task.project_id, ProjectModel.is_active == True
        )
    )
    db_project = db_project_result.first()
    if not db_project:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Project not found or inactive",
        )

    await db.execute(
        update(TaskModel).where(TaskModel.id == task_id).values(**task.model_dump())
    )
    await db.commit()
    await db.refresh(db_task)
    return db_task
