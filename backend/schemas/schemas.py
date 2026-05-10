"""Pydantic Schemas — Request & Response validation"""

from pydantic import BaseModel, EmailStr, validator, Field
from typing import Optional, List, Any
from datetime import datetime
from enum import Enum


class DifficultyEnum(str, Enum):
    beginner = "beginner"
    intermediate = "intermediate"
    advanced = "advanced"


# === USER SCHEMAS ===
class UserCreate(BaseModel):
    email: EmailStr
    username: str = Field(..., min_length=3, max_length=50, pattern=r'^[a-zA-Z0-9_]+$')
    password: str = Field(..., min_length=8, max_length=100)
    full_name: Optional[str] = Field(None, max_length=200)

    @validator('password')
    def password_strength(cls, v):
        if not any(c.isupper() for c in v):
            raise ValueError('Password must contain at least one uppercase letter')
        if not any(c.isdigit() for c in v):
            raise ValueError('Password must contain at least one digit')
        return v


class UserResponse(BaseModel):
    id: int
    email: str
    username: str
    full_name: Optional[str]
    is_active: bool
    created_at: Optional[datetime]

    class Config:
        from_attributes = True


class Token(BaseModel):
    access_token: str
    token_type: str


# === BLOG SCHEMAS ===
class BlogResponse(BaseModel):
    id: int
    title: str
    slug: str
    excerpt: Optional[str]
    content: str
    meta_description: Optional[str]
    featured_image: Optional[str]
    is_featured: bool
    view_count: int
    reading_time: int
    created_at: Optional[datetime]
    published_at: Optional[datetime]

    class Config:
        from_attributes = True


class BlogListResponse(BaseModel):
    id: int
    title: str
    slug: str
    excerpt: Optional[str]
    featured_image: Optional[str]
    is_featured: bool
    view_count: int
    reading_time: int
    published_at: Optional[datetime]

    class Config:
        from_attributes = True


class BlogCreate(BaseModel):
    title: str = Field(..., min_length=10, max_length=300)
    slug: str = Field(..., min_length=5, max_length=320)
    excerpt: Optional[str] = Field(None, max_length=500)
    content: str = Field(..., min_length=100)
    meta_description: Optional[str] = Field(None, max_length=160)
    meta_keywords: Optional[str] = Field(None, max_length=300)
    featured_image: Optional[str] = None
    category_id: Optional[int] = None
    is_published: bool = False
    is_featured: bool = False


# === QUESTION SCHEMAS ===
class QuestionResponse(BaseModel):
    id: int
    question: str
    answer: str
    code_example: Optional[str]
    difficulty: str
    topic: Optional[str]
    view_count: int

    class Config:
        from_attributes = True


class QuestionCreate(BaseModel):
    question: str = Field(..., min_length=10, max_length=1000)
    answer: str = Field(..., min_length=20)
    code_example: Optional[str] = None
    difficulty: DifficultyEnum = DifficultyEnum.beginner
    topic: Optional[str] = Field(None, max_length=100)
    category_id: Optional[int] = None


# === CONTACT SCHEMAS ===
class ContactCreate(BaseModel):
    name: str = Field(..., min_length=2, max_length=200)
    email: EmailStr
    subject: Optional[str] = Field(None, max_length=300)
    message: str = Field(..., min_length=20, max_length=2000)


class ContactResponse(BaseModel):
    id: int
    name: str
    email: str
    subject: Optional[str]
    created_at: Optional[datetime]

    class Config:
        from_attributes = True


# === SEARCH SCHEMAS ===
class SearchResult(BaseModel):
    id: int
    title: str
    slug: str
    excerpt: Optional[str]
    type: str  # "blog" | "question"
    url: str


# === PAGINATION ===
class PaginatedResponse(BaseModel):
    items: List[Any]
    total: int
    page: int
    limit: int
    pages: int
