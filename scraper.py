import requests

def get_top_posts(subreddit, limit=5):
    url = f"https://www.reddit.com/r/{subreddit}/top/.json?limit={limit}&t=day"
    headers = {"User-Agent": "daily-digest-bot"}
    response = requests.get(url, headers=headers).json()

    posts = []
    for post in response["data"]["children"]:
        data = post["data"]
        posts.append({
            "title": data["title"],
            "text": data.get("selftext", "")[:500],
            "upvotes": data["score"],
            "url": "https://www.reddit.com" + data["permalink"]
        })
    return posts
