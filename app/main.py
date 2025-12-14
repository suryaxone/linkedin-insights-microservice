from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from app.database import engine, get_db
from app.models import Base, Page, Post, Comment, Employee, Follower
from app.services.page_service import get_or_create_page

app = FastAPI(title="LinkedIn Insights Service")

Base.metadata.create_all(bind=engine)


@app.get("/")
def root():
    return {"message": "LinkedIn Insights API running"}


@app.get("/pages/{page_id}")
async def get_page(page_id: str, db: Session = Depends(get_db)):
    page = await get_or_create_page(page_id, db)
    return {
        "id": page.id,
        "name": page.name,
        "industry": page.industry,
        "followers": page.followers_count
    }


@app.get("/pages/{page_id}/posts")
def get_posts(page_id: str, db: Session = Depends(get_db)):
    page = db.query(Page).filter(Page.linkedin_page_id == page_id).first()
    posts = db.query(Post).filter(Post.page_id == page.id).all()
    return posts


@app.get("/posts/{post_id}/comments")
def get_post_comments(post_id: int, db: Session = Depends(get_db)):
    comments = db.query(Comment).filter(Comment.post_id == post_id).all()
    return [
        {"author": c.author, "text": c.text}
        for c in comments
    ]


@app.get("/pages/{page_id}/employees")
def get_employees(page_id: str, db: Session = Depends(get_db)):
    page = db.query(Page).filter(Page.linkedin_page_id == page_id).first()
    return db.query(Employee).filter(Employee.page_id == page.id).all()


@app.get("/pages/{page_id}/followers")
def get_followers(page_id: str, db: Session = Depends(get_db)):
    page = db.query(Page).filter(Page.linkedin_page_id == page_id).first()
    return db.query(Follower).filter(Follower.page_id == page.id).all()

from typing import Optional
from app.models import Page

@app.get("/pages/search")
def search_pages(
    min_followers: int = 0,
    max_followers: int = 1_000_000,
    industry: Optional[str] = None,
    name: Optional[str] = None,
    page: int = 1,
    limit: int = 10,
    db: Session = Depends(get_db)
):
    query = db.query(Page).filter(
        Page.followers_count >= min_followers,
        Page.followers_count <= max_followers
    )

    if industry:
        query = query.filter(Page.industry.ilike(f"%{industry}%"))

    if name:
        query = query.filter(Page.name.ilike(f"%{name}%"))

    total_records = query.count()

    results = query.offset((page - 1) * limit).limit(limit).all()

    return {
        "page": page,
        "limit": limit,
        "total_records": total_records,
        "data": [
            {
                "id": p.id,
                "linkedin_page_id": p.linkedin_page_id,
                "name": p.name,
                "industry": p.industry,
                "followers_count": p.followers_count
            }
            for p in results
        ]
    }
