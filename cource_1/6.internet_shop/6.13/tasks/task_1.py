from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from database import get_async_db
from app.schemas.project import ProjectSchema
from app.models.project import ProjectModel
from sqlalchemy import select

router = APIRouter(
    prefix="/projects",
    tags=["projects"],
)


@router.get("/", response_model=list[ProjectSchema])
async def get_all_products(db: AsyncSession = Depends(get_async_db)):
    result = await db.scalars(
        select(ProjectModel).where(ProjectModel.is_active == True)
    )
    return result.all()
