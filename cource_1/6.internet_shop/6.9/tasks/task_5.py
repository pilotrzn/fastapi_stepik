from fastapi import APIRouter, Depends, status, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from app.models.post import PostModel
from sqlalchemy import select

router = APIRouter(
    prefix="/posts",
    tags=["posts"],
)


@router.delete("/{post_id}", status_code=status.HTTP_200_OK)
async def delete_post(post_id: int, db: Session = Depends(get_db)):
    db_post = db.scalars(
        select(PostModel).where(PostModel.id == post_id, PostModel.is_active == True)
    ).first()
    if not db_post:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Post not found or inactive",
        )
    # более лаконичный update
    db_post.is_active = False
    db.commit()
    return {"status": "success", "message": "Post marked as inactive"}
