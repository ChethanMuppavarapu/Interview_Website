"""Search Route"""
from fastapi import APIRouter, Query, Depends, Request
from sqlalchemy.orm import Session
from sqlalchemy import or_
from slowapi import Limiter
from slowapi.util import get_remote_address
from database.connection import get_db
from models.models import Blog, InterviewQuestion

router = APIRouter()
limiter = Limiter(key_func=get_remote_address)

@router.get("/")
@limiter.limit("30/minute")
async def search(request: Request, q: str = Query(..., min_length=2, max_length=100), db: Session = Depends(get_db)):
    blogs = db.query(Blog).filter(
        Blog.is_published == True,
        or_(Blog.title.contains(q), Blog.excerpt.contains(q))
    ).limit(5).all()

    questions = db.query(InterviewQuestion).filter(
        InterviewQuestion.is_published == True,
        InterviewQuestion.question.contains(q)
    ).limit(5).all()

    results = []
    for b in blogs:
        results.append({"id": b.id, "title": b.title, "slug": b.slug, "type": "blog", "url": f"/pages/blog/{b.slug}.html"})
    for q_item in questions:
        results.append({"id": q_item.id, "title": q_item.question[:80], "slug": str(q_item.id), "type": "question", "url": f"/pages/interview-questions.html#q-{q_item.id}"})

    return {"query": q, "results": results, "total": len(results)}
