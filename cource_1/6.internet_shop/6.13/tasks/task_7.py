from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession
from database import get_async_db
from app.schemas.category import CategoryCreate, CategorySchema
from app.models.category import CategoryModel
from sqlalchemy import select

router = APIRouter()


@router.post("/", response_model=CategorySchema, status_code=status.HTTP_201_CREATED)
async def create_ticket(
    category: CategoryCreate, db: AsyncSession = Depends(get_async_db)
):

    db_category = CategoryModel(**category.model_dump())
    db.add(db_category)
    await db.commit()
    await db.refresh(db_category)
    return db_category
