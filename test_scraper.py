from scraper import get_top_posts

posts = get_top_posts("technology")
for p in posts:
    print(p["title"], "-", p["upvotes"], "upvotes")
    print(p["url"])
    print("---")
