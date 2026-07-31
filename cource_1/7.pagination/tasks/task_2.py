from pydantic import BaseModel, Field, ConfigDict
from fastapi import APIRouter, Depends, Query
from sqlalchemy import select, func
from app.db import AsyncSession, get_async_db
from app.models import Order as OrderModel
from app.schemas import Order as OrderSchema


class Order(BaseModel):
    id: int
    user_id: int
    total_price: float
    status: str
    is_active: bool = True

    model_config = ConfigDict(from_attributes=True)


class OrderList(BaseModel):
    """
    Список пагинации для заказов.
    """

    items: list[Order] = Field(description="Заказы для текущей страницы")
    total: int = Field(ge=0, description="Общее количество заказов")
    page: int = Field(ge=1, description="Номер текущей страницы")
    page_size: int = Field(ge=1, description="Количество элементов на странице")

    model_config = ConfigDict(from_attributes=True)  # Для чтения из ORM-объектов


router = APIRouter(
    prefix="/orders",
    tags=["orders"],
)


@router.get("/", response_model=OrderList)
async def get_all_orders(
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    db: AsyncSession = Depends(get_async_db),
):
    """
    Возвращает список всех активных заказов
    """
    # Формируем список фильтров
    filters = [OrderModel.is_active == True]

    # Подсчёт общего количества с учётом фильтров
    total_stmt = select(func.count()).select_from(OrderModel).where(*filters)
    total = await db.scalar(total_stmt) or 0

    # Выборка товаров с фильтрами и пагинацией
    orders_stmt = (
        select(OrderModel)
        .where(*filters)
        .order_by(OrderModel.id)
        .offset((page - 1) * page_size)
        .limit(page_size)
    )
    items = (await db.scalars(orders_stmt)).all()

    return {
        "items": items,
        "total": total,
        "page": page,
        "page_size": page_size,
    }
