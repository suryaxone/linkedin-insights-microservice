async def scrape_linkedin_page(page_id: str):
    return {
        "linkedin_page_id": page_id,
        "url": f"https://www.linkedin.com/company/{page_id}/",
        "name": page_id.capitalize(),
        "description": "LinkedIn company page description (scraping restricted)",
        "industry": "Technology",
        "followers_count": 25000,

        "posts": [
            {
                "content": "Sample post 1",
                "comments": [
                    {"author": "Vinay", "text": "Great post!"},
                    {"author": "Abhilash", "text": "Very informative"}
                ]
            },
            {
                "content": "Sample post 2",
                "comments": [
                    {"author": "Vishnu", "text": "Nice work"}
                ]
            }
        ],

        "employees": [
            {"name": "Surya Prakash", "designation": "Backend Developer"},
            {"name": "Rahul Kumar", "designation": "AI Engineer"}
        ],

        "followers": [
            {"name": "Follower One"},
            {"name": "Follower Two"}
        ]
    }
