"""Interview Questions Route"""
from fastapi import APIRouter, Depends, Query, Request
from sqlalchemy.orm import Session
from typing import Optional
from slowapi import Limiter
from slowapi.util import get_remote_address
from database.connection import get_db
from models.models import InterviewQuestion
from schemas.schemas import QuestionResponse, PaginatedResponse

router = APIRouter()
limiter = Limiter(key_func=get_remote_address)

@router.get("/", response_model=PaginatedResponse)
@limiter.limit("60/minute")
async def get_questions(
    request: Request,
    page: int = Query(1, ge=1),
    limit: int = Query(20, ge=1, le=100),
    difficulty: Optional[str] = None,
    topic: Optional[str] = None,
    db: Session = Depends(get_db)
):
    query = db.query(InterviewQuestion).filter(InterviewQuestion.is_published == True)
    if difficulty:
        query = query.filter(InterviewQuestion.difficulty == difficulty)
    if topic:
        query = query.filter(InterviewQuestion.topic == topic)
    total = query.count()
    items = query.offset((page - 1) * limit).limit(limit).all()
    return {"items": items, "total": total, "page": page, "limit": limit, "pages": (total + limit - 1) // limit}
