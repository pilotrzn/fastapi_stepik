from fastapi import APIRouter, HTTPException, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession
from database import get_async_db

from app.models.review import ReviewModel
from app.models.product import ProductModel
from sqlalchemy import select, update

router = APIRouter()


@router.delete("/{review_id}", status_code=status.HTTP_200_OK)
async def delete_product(review_id: int, db: AsyncSession = Depends(get_async_db)):

    db_review = await db.scalars(
        select(ReviewModel).where(
            ReviewModel.id == review_id, ReviewModel.is_active == True
        )
    )
    review = db_review.first()
    if not review:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Review not found or inactive",
        )

    db_product = await db.scalars(
        select(ProductModel).where(
            ProductModel.id == review.product_id, ProductModel.is_active == True
        )
    )
    product = db_product.first()
    if not product:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Product not found or inactive",
        )

    review.is_active = False
    await db.commit()
    await db.refresh(review)
    return {"status": "success", "message": "Review marked as inactive"}
