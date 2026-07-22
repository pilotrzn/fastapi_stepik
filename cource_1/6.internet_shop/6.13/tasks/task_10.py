from fastapi import APIRouter, HTTPException, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession
from database import get_async_db

from app.models.promocode import PromoCodeModel
from sqlalchemy import select, update

router = APIRouter()


@router.delete("/{promocode_id}", status_code=status.HTTP_200_OK)
async def delete_product(promocode_id: int, db: AsyncSession = Depends(get_async_db)):

    db_promocode = await db.scalars(
        select(PromoCodeModel).where(
            PromoCodeModel.id == promocode_id, PromoCodeModel.is_active == True
        )
    )
    promocode = db_promocode.first()
    if not promocode:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="PromoCode not found or inactive",
        )

    promocode.is_active = False
    await db.commit()
    await db.refresh(promocode)
    return {"status": "success", "message": "PromoCode marked as inactive"}
