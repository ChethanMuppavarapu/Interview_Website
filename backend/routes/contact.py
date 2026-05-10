"""Contact Route"""
from fastapi import APIRouter, Depends, Request
from slowapi import Limiter
from slowapi.util import get_remote_address
from sqlalchemy.orm import Session
from database.connection import get_db
from models.models import ContactMessage
from schemas.schemas import ContactCreate, ContactResponse
from utils.security import sanitize_input

router = APIRouter()
limiter = Limiter(key_func=get_remote_address)

@router.post("/", response_model=ContactResponse, status_code=201)
@limiter.limit("3/minute")
async def submit_contact(request: Request, data: ContactCreate, db: Session = Depends(get_db)):
    msg = ContactMessage(
        name=sanitize_input(data.name),
        email=sanitize_input(data.email),
        subject=sanitize_input(data.subject or ""),
        message=sanitize_input(data.message)
    )
    db.add(msg)
    db.commit()
    db.refresh(msg)
    return msg
