"""Blog API Routes"""

from fastapi import APIRouter, Depends, HTTPException, Query, Request
from sqlalchemy.orm import Session
from sqlalchemy import desc
from typing import Optional
from slowapi import Limiter
from slowapi.util import get_remote_address

from database.connection import get_db
from models.models import Blog, Category
from schemas.schemas import BlogResponse, BlogListResponse, PaginatedResponse

router = APIRouter()
limiter = Limiter(key_func=get_remote_address)


@router.get("/", response_model=PaginatedResponse)
@limiter.limit("60/minute")
async def get_blogs(
    request: Request,
    page: int = Query(1, ge=1),
    limit: int = Query(10, ge=1, le=50),
    category: Optional[str] = None,
    tag: Optional[str] = None,
    featured: Optional[bool] = None,
    db: Session = Depends(get_db)
):
    """Get paginated published blog posts."""
    query = db.query(Blog).filter(Blog.is_published == True)

    if category:
        query = query.join(Category).filter(Category.slug == category)
    if featured is not None:
        query = query.filter(Blog.is_featured == featured)

    total = query.count()
    blogs = query.order_by(desc(Blog.published_at)).offset((page - 1) * limit).limit(limit).all()

    return {
        "items": blogs,
        "total": total,
        "page": page,
        "limit": limit,
        "pages": (total + limit - 1) // limit
    }


@router.get("/{slug}", response_model=BlogResponse)
@limiter.limit("60/minute")
async def get_blog_by_slug(request: Request, slug: str, db: Session = Depends(get_db)):
    """Get a single blog post by slug."""
    blog = db.query(Blog).filter(Blog.slug == slug, Blog.is_published == True).first()
    if not blog:
        raise HTTPException(status_code=404, detail="Blog post not found")

    # Increment view count
    blog.view_count = (blog.view_count or 0) + 1
    db.commit()

    return blog


@router.get("/category/{category_slug}", response_model=PaginatedResponse)
@limiter.limit("60/minute")
async def get_blogs_by_category(
    request: Request,
    category_slug: str,
    page: int = Query(1, ge=1),
    limit: int = Query(10, ge=1, le=50),
    db: Session = Depends(get_db)
):
    """Get blogs filtered by category."""
    category = db.query(Category).filter(Category.slug == category_slug).first()
    if not category:
        raise HTTPException(status_code=404, detail="Category not found")

    query = db.query(Blog).filter(Blog.category_id == category.id, Blog.is_published == True)
    total = query.count()
    blogs = query.order_by(desc(Blog.published_at)).offset((page - 1) * limit).limit(limit).all()

    return {"items": blogs, "total": total, "page": page, "limit": limit, "pages": (total + limit - 1) // limit}
