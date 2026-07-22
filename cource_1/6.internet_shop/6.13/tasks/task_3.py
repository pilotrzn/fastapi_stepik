from fastapi import APIRouter, HTTPException, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession
from database import get_async_db
from app.schemas.ticket import TicketCreate, TicketSchema
from app.models.ticket import TicketModel
from app.models.user import UserModel
from sqlalchemy import select

router = APIRouter(
    prefix="/tickets",
    tags=["tickets"],
)


@router.post("/", response_model=TicketSchema, status_code=status.HTTP_201_CREATED)
async def create_ticket(ticket: TicketCreate, db: AsyncSession = Depends(get_async_db)):
    user_result = await db.scalars(
        select(UserModel).where(
            UserModel.id == ticket.user_id, UserModel.is_active == True
        )
    )
    user = user_result.first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="User not found or inactive",
        )
    db_ticket = TicketModel(**ticket.model_dump())
    db.add(db_ticket)
    await db.commit()
    await db.refresh(db_ticket)
    return db_ticket
