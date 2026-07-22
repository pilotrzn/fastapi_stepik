from fastapi import APIRouter, HTTPException, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession
from database import get_async_db
from app.schemas.message import MessageSchema
from app.models.message import MessageModel
from sqlalchemy import select

router = APIRouter(
    prefix="/messages",
    tags=["messages"],
)


@router.get("/{message_id}", response_model=MessageSchema)
async def get_message(message_id: int, db: AsyncSession = Depends(get_async_db)):
    """
    Возвращает детальную информацию о товаре по его ID.
    """
    db_message_result = await db.scalars(
        select(MessageModel).where(
            MessageModel.id == message_id, MessageModel.is_active == True
        )
    )
    db_message = db_message_result.first()
    if not db_message:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Message not found or inactive",
        )
    return db_message
