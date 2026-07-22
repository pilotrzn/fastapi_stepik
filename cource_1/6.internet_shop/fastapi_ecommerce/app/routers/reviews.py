from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import APIRouter, Depends, HTTPException, status
from app.db_depends import get_async_db
from app.schemas import ReviewCreate, Review as ReviewSchema
from app.models import Review as ReviewModel
from app.models import User as UserModel
from app.models import Product as ProductModel
from sqlalchemy import select, func
from app.auth import require_role

# Создаём маршрутизатор для отзывов
router = APIRouter(
    prefix="/reviews",
    tags=["reviews"],
)


@router.get("/", response_model=list[ReviewSchema])
async def get_all_reviews(db: AsyncSession = Depends(get_async_db)):
    """
    Возвращает список всех отзывов
    """
    result = await db.scalars(select(ReviewModel).where(ReviewModel.is_active == True))
    return result.all()


@router.post("/", response_model=ReviewSchema, status_code=status.HTTP_201_CREATED)
async def create_review(
    review: ReviewCreate,
    db: AsyncSession = Depends(get_async_db),
    current_user: UserModel = Depends(require_role("buyer")),
):
    """
    Создаёт новый отзыв для указанного товара.
    """
    db_product_result = await db.scalars(
        select(ProductModel).where(
            ProductModel.id == review.product_id, ProductModel.is_active == True
        )
    )
    product = db_product_result.first()
    if not product:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Product not found or inactive",
        )
    # Отправляем отзыв от текущего пользователя
    db_review = ReviewModel(**review.model_dump(), user_id=current_user.id)
    db.add(db_review)
    await db.commit()
    # обновляем рейтинг
    await update_product_rating(db=db, product_id=review.product_id)
    return db_review


@router.delete("/{review_id}")
async def delete_review(
    review_id: int,
    db: AsyncSession = Depends(get_async_db),
    current_user: UserModel = Depends(require_role(["buyer", "admin"])),
):
    """
    Выполняет мягкое удаление отзыва, если он принадлежит текущему продавцу или это админ.
    """
    # Проверяем, существует ли активный товар
    review_result = await db.scalars(
        select(ReviewModel).where(
            ReviewModel.id == review_id, ReviewModel.is_active == True
        )
    )
    review: ReviewModel | None = (
        review_result.first()
    )  # добавил аннотацию для наглядности
    if not review:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Review not found or inactive",
        )
    # если не владелец и не админ
    if current_user.id != review.user_id and current_user.role != "admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Только автор отзыва или админ может удалять отзыв",
        )

    # Устанавливаем is_active=False
    review.is_active = False
    await db.commit()
    await db.refresh(review)
    await update_product_rating(product_id=review.product_id, db=db)
    return {"message": "Review deleted"}


async def update_product_rating(product_id: int, db: AsyncSession):
    """
    Функция, обновляющая средний рейтинг товара по оценкам в отзывах
    """
    result = await db.execute(
        select(func.avg(ReviewModel.grade)).where(
            ReviewModel.product_id == product_id, ReviewModel.is_active == True
        )
    )
    avg_rating = result.scalar() or 0.0
    product: ProductModel | None = await db.get(ProductModel, product_id)
    if product:
        product.rating = avg_rating
        await db.commit()
