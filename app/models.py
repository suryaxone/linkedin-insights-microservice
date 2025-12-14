from sqlalchemy import Column, Integer, String, Text, ForeignKey
from app.database import Base


class Page(Base):
    __tablename__ = "pages"

    id = Column(Integer, primary_key=True)
    linkedin_page_id = Column(String, unique=True, index=True)
    name = Column(String)
    url = Column(String)
    description = Column(Text)
    industry = Column(String)
    followers_count = Column(Integer)


class Post(Base):
    __tablename__ = "posts"

    id = Column(Integer, primary_key=True)
    content = Column(Text)
    page_id = Column(Integer, ForeignKey("pages.id"))


class Comment(Base):
    __tablename__ = "comments"

    id = Column(Integer, primary_key=True)
    author = Column(String)
    text = Column(Text)
    post_id = Column(Integer, ForeignKey("posts.id"))


class Employee(Base):
    __tablename__ = "employees"

    id = Column(Integer, primary_key=True)
    name = Column(String)
    designation = Column(String)
    page_id = Column(Integer, ForeignKey("pages.id"))


class Follower(Base):
    __tablename__ = "followers"

    id = Column(Integer, primary_key=True)
    name = Column(String)
    page_id = Column(Integer, ForeignKey("pages.id"))
