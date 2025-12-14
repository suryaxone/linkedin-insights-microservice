from sqlalchemy.orm import Session
from app.models import Page, Post, Comment, Employee, Follower
from app.scraper.linkedin_scraper import scrape_linkedin_page


async def get_or_create_page(page_id: str, db: Session):

    page = db.query(Page).filter(Page.linkedin_page_id == page_id).first()
    if page:
        return page

    data = await scrape_linkedin_page(page_id)

    page = Page(
        linkedin_page_id=data["linkedin_page_id"],
        name=data["name"],
        url=data["url"],
        description=data["description"],
        industry=data["industry"],
        followers_count=data["followers_count"],
    )
    db.add(page)
    db.commit()
    db.refresh(page)

    # POSTS + COMMENTS
    for post_data in data["posts"]:
        post = Post(
            content=post_data["content"],
            page_id=page.id
        )
        db.add(post)
        db.commit()
        db.refresh(post)

        for c in post_data["comments"]:
            comment = Comment(
                author=c["author"],
                text=c["text"],
                post_id=post.id
            )
            db.add(comment)

    # EMPLOYEES
    for emp in data["employees"]:
        db.add(Employee(
            name=emp["name"],
            designation=emp["designation"],
            page_id=page.id
        ))

    # FOLLOWERS
    for f in data["followers"]:
        db.add(Follower(
            name=f["name"],
            page_id=page.id
        ))

    db.commit()
    return page
