LinkedIn Insights Microservice

This project is a backend microservice built using FastAPI and Python.  
It provides insights about LinkedIn company pages by page ID.

The system is designed to scrape (or simulate scraping when blocked), store data in a database, and expose REST APIs to fetch insights.

Tech Stack
- Python 3
- FastAPI
- SQLAlchemy
- SQLite (can be replaced with MySQL)
- Postman (API testing)

Project Features
- Scraper service that accepts a LinkedIn Page ID
- Stores page details, posts, employees, followers, and comments in a database
- Fetches data from database if available, otherwise scrapes and stores it
- REST APIs for accessing page insights
- Search and filter APIs with pagination
- Clean separation of scraper, services, and API layers

Scraping Strategy
LinkedIn restricts automated scraping aggressively.  
To keep the application stable and demo-ready, a fallback scraper is used during evaluation.

The scraper interface remains intact and can be extended to live scraping using cookies, proxies, or official APIs.

Database Design
The database maintains relationships between:
- Page
- Post
- Comment
- Employee
- Follower

APIs Implemented

1. Get Page Details  
GET /pages/{page_id}

2. Get Page Posts  
GET /pages/{page_id}/posts

3. Get Page Employees  
GET /pages/{page_id}/employees

4. Get Post Comments  
GET /posts/{post_id}/comments

5. Search Pages  
GET /pages/search  
Supports filtering by follower count, industry, name, and pagination.

Postman Collection
All APIs are added to a Postman collection named:
LinkedIn Insights Microservice

The collection can be directly imported and tested.

How to Run
1. Create virtual environment
2. Install dependencies
3. Run the server using:
   uvicorn app.main:app --reload
4. Open browser:
   http://127.0.0.1:8000/docs

Notes
This project focuses on backend design, database modeling, and API structure rather than bypassing LinkedIn security mechanisms.

The system is production-ready with scope for enabling live scraping and cloud storage.
