from fastapi import APIRouter, HTTPException, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession
from database import get_async_db
from app.schemas.subscription import SubscriptionUpdate, SubscriptionSchema
from app.models.subscription import SubscriptionModel
from app.models.user import UserModel
from sqlalchemy import select, update

router = APIRouter()


@router.put(
    "/{subscription_id}",
    response_model=SubscriptionSchema,
    status_code=status.HTTP_200_OK,
)
async def update_subscription(
    subscription_id: int,
    subscription: SubscriptionUpdate,
    db: AsyncSession = Depends(get_async_db),
):
    db_subscription_result = await db.scalars(
        select(SubscriptionModel).where(
            SubscriptionModel.id == subscription_id, SubscriptionModel.is_active == True
        )
    )
    db_subscription = db_subscription_result.first()
    if not db_subscription:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Subscription not found or inactive",
        )

    db_user_result = await db.scalars(
        select(UserModel).where(
            UserModel.id == db_subscription.user_id, UserModel.is_active == True
        )
    )
    db_user = db_user_result.first()
    if not db_user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found or inactive",
        )

    await db.execute(
        update(SubscriptionModel)
        .where(SubscriptionModel.id == subscription_id)
        .values(**subscription.model_dump())
    )
    await db.commit()
    await db.refresh(db_subscription)
    return db_subscription
