from fastapi import FastAPI, Depends, HTTPException, UploadFile, File, Form, Query
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from sqlalchemy.orm import Session
from sqlalchemy import or_, desc
from pydantic import BaseModel
from typing import Optional
from datetime import datetime
import os
import uuid

import models
from database import engine, get_db

# ==================== CREATE TABLES ====================
models.Base.metadata.create_all(bind=engine)

# ==================== APP SETUP ====================
app = FastAPI(title="Tech Blog API - No Auth")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Static files for uploads
UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)
app.mount("/uploads", StaticFiles(directory=UPLOAD_DIR), name="uploads")

# ==================== SCHEMAS ====================
class PostCreate(BaseModel):
    title: str
    content: str
    description: Optional[str] = None
    author_name: str = "Anonymous"

# ==================== HELPER FUNCTIONS ====================
def format_post(post):
    """Format post response"""
    return {
        "id": post.id,
        "title": post.title,
        "content": post.content,
        "description": post.description,
        "image": post.image,
        "author": {
            "username": post.author_name,
        },
        "views": post.views,
        "likes_count": post.likes,
        "created_at": post.created_at.isoformat(),
        "updated_at": post.updated_at.isoformat()
    }

# ==================== POSTS ROUTES ====================
@app.get("/api/posts")
def get_posts(
    page: int = Query(1, ge=1),
    limit: int = Query(10, ge=1, le=100),
    search: Optional[str] = Query(None),
    db: Session = Depends(get_db)
):
    """Get all posts with pagination and search"""
    skip = (page - 1) * limit
    query = db.query(models.Post)
    
    # Search filter
    if search:
        search_filter = f"%{search}%"
        query = query.filter(
            or_(
                models.Post.title.ilike(search_filter),
                models.Post.description.ilike(search_filter),
                models.Post.content.ilike(search_filter)
            )
        )
    
    # Order by latest first
    query = query.order_by(desc(models.Post.created_at))
    
    # Get total count
    total = query.count()
    
    # Get paginated posts
    posts = query.offset(skip).limit(limit).all()
    
    # Format posts
    formatted_posts = [format_post(post) for post in posts]
    
    return {
        "posts": formatted_posts,
        "total": total,
        "page": page,
        "limit": limit,
        "pages": (total + limit - 1) // limit if total > 0 else 0,
        "has_next": page * limit < total,
        "has_prev": page > 1
    }

@app.get("/api/posts/{post_id}")
def get_post(post_id: int, db: Session = Depends(get_db)):
    """Get single post by ID and increment view count"""
    post = db.query(models.Post).filter(models.Post.id == post_id).first()
    
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")
    
    # Increment views
    post.views += 1
    db.commit()
    db.refresh(post)
    
    return format_post(post)

@app.post("/api/posts")
async def create_post(
    title: str = Form(...),
    content: str = Form(...),
    description: Optional[str] = Form(None),
    author_name: str = Form("Anonymous"),
    image: Optional[UploadFile] = File(None),
    db: Session = Depends(get_db)
):
    """Create new post - NO AUTH REQUIRED"""
    
    # Handle image upload
    image_path = None
    if image:
        ext = os.path.splitext(image.filename)[1]
        filename = f"{uuid.uuid4()}{ext}"
        filepath = os.path.join(UPLOAD_DIR, filename)
        
        with open(filepath, "wb") as f:
            content_bytes = await image.read()
            f.write(content_bytes)
        
        image_path = f"/uploads/{filename}"
    
    # Create post
    db_post = models.Post(
        title=title,
        content=content,
        description=description,
        author_name=author_name,
        image=image_path
    )
    db.add(db_post)
    db.commit()
    db.refresh(db_post)
    
    return format_post(db_post)

@app.put("/api/posts/{post_id}")
async def update_post(
    post_id: int,
    title: Optional[str] = Form(None),
    content: Optional[str] = Form(None),
    description: Optional[str] = Form(None),
    image: Optional[UploadFile] = File(None),
    db: Session = Depends(get_db)
):
    """Update post - NO AUTH CHECK"""
    
    # Get post
    db_post = db.query(models.Post).filter(models.Post.id == post_id).first()
    
    if not db_post:
        raise HTTPException(status_code=404, detail="Post not found")
    
    # Update fields
    if title:
        db_post.title = title
    if content:
        db_post.content = content
    if description:
        db_post.description = description
    
    # Handle image upload
    if image:
        ext = os.path.splitext(image.filename)[1]
        filename = f"{uuid.uuid4()}{ext}"
        filepath = os.path.join(UPLOAD_DIR, filename)
        
        with open(filepath, "wb") as f:
            content_bytes = await image.read()
            f.write(content_bytes)
        
        db_post.image = f"/uploads/{filename}"
    
    db_post.updated_at = datetime.utcnow()
    db.commit()
    db.refresh(db_post)
    
    return format_post(db_post)

@app.delete("/api/posts/{post_id}")
def delete_post(post_id: int, db: Session = Depends(get_db)):
    """Delete post - NO AUTH CHECK"""
    
    db_post = db.query(models.Post).filter(models.Post.id == post_id).first()
    
    if not db_post:
        raise HTTPException(status_code=404, detail="Post not found")
    
    # Delete image if exists
    if db_post.image:
        image_path = db_post.image.replace("/uploads/", "")
        filepath = os.path.join(UPLOAD_DIR, image_path)
        if os.path.exists(filepath):
            os.remove(filepath)
    
    db.delete(db_post)
    db.commit()
    
    return {"message": "Post deleted successfully"}

@app.post("/api/posts/{post_id}/like")
def toggle_like(post_id: int, db: Session = Depends(get_db)):
    """Increment like count"""
    
    post = db.query(models.Post).filter(models.Post.id == post_id).first()
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")
    
    # Simple increment
    post.likes += 1
    db.commit()
    db.refresh(post)
    
    return {"liked": True, "likes_count": post.likes}

# ==================== HEALTH CHECK ====================
@app.get("/")
def root():
    return {
        "message": "Tech Blog API - No Auth",
        "version": "1.0.0",
        "docs": "/docs"
    }

@app.get("/health")
def health():
    return {"status": "healthy"}