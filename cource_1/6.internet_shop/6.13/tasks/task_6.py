from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from database import get_async_db
from app.schemas.order import OrderSchema
from app.models.order import OrderModel
from sqlalchemy import select

router = APIRouter()


@router.get("/", response_model=list[OrderSchema])
async def get_all_orders(db: AsyncSession = Depends(get_async_db)):
    result = await db.scalars(select(OrderModel).where(OrderModel.is_active == True))
    return result.all()
