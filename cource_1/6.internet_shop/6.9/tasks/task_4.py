from fastapi import APIRouter, Depends, status, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from app.models.review import ReviewModel
from app.schemas.review import ReviewCreate, ReviewSchema
from app.models.product import ProductModel
from sqlalchemy import select, update

router = APIRouter(
    prefix="/reviews",
    tags=["reviews"],
)


@router.put("/{review_id}", response_model=ReviewSchema, status_code=status.HTTP_200_OK)
async def update_review(
    review_id: int, review: ReviewCreate, db: Session = Depends(get_db)
):
    db_review = db.scalars(
        select(ReviewModel).where(
            ReviewModel.id == review_id, ReviewModel.is_active == True
        )
    ).first()
    if not db_review:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Review not found or inactive",
        )

    product = db.scalars(
        select(ProductModel.id == db_review.product_id, ProductModel.is_active == True)
    ).first()
    if not product:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Product not found or inactive",
        )

    db.execute(
        update(ReviewModel)
        .where(ReviewModel.id == review_id)
        .values(**review.model_dump())
    )
    db.commit()
    db.refresh(db_review)
    return db_review
