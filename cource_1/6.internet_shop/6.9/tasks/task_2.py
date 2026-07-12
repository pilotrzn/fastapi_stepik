from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from database import get_db
from app.models.category import CategoryModel
from app.schemas.category import CategorySchema, CategoryCreate
from sqlalchemy import select

router = APIRouter(
    prefix="/categories",
    tags=["categories"],
)


@router.post("/", response_model=CategorySchema, status_code=status.HTTP_201_CREATED)
async def create_category(category: CategoryCreate, db: Session = Depends(get_db)):
    db_category = CategoryModel(**category.model_dump())
    db.add(db_category)
    db.commit()
    db.refresh(db_category)
    return db_category
