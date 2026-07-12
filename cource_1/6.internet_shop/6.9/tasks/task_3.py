from fastapi import APIRouter, Depends, status, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from app.models.order import OrderModel
from app.schemas.order import OrderSchema
from app.models.user import UserModel
from sqlalchemy import select

router = APIRouter(
    prefix="/orders",
    tags=["orders"],
)


@router.get("/{order_id}", response_model=OrderSchema)
async def get_order_by_id(order_id: int, db: Session = Depends(get_db)):
    order = db.scalars(
        select(OrderModel).where(
            OrderModel.id == order_id, OrderModel.is_active == True
        )
    ).first()
    if not order:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Order ot found"
        )
    user = db.scalars(
        select(UserModel).where(
            UserModel.id == order.user_id, UserModel.is_active == True
        )
    ).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="User not found"
        )
    return order
