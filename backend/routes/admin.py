"""Admin Route — Protected"""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database.connection import get_db

router = APIRouter()

@router.get("/dashboard")
async def admin_dashboard(db: Session = Depends(get_db)):
    from models.models import Blog, InterviewQuestion, User, ContactMessage
    return {
        "blogs": db.query(Blog).count(),
        "questions": db.query(InterviewQuestion).count(),
        "users": db.query(User).count(),
        "messages": db.query(ContactMessage).filter(ContactMessage.is_read == False).count(),
    }
