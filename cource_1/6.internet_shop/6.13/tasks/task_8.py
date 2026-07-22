from fastapi import APIRouter, HTTPException, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession
from database import get_async_db
from app.schemas.event import EventSchema
from app.models.event import EventModel
from sqlalchemy import select

router = APIRouter()


@router.get("/{event_id}", response_model=EventSchema)
async def get_event(event_id: int, db: AsyncSession = Depends(get_async_db)):
    db_event_result = await db.scalars(
        select(EventModel).where(
            EventModel.id == event_id, EventModel.is_active == True
        )
    )
    db_event = db_event_result.first()
    if not db_event:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Event not found or inactive",
        )
    return db_event
