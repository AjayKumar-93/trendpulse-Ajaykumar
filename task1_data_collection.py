import requests
import json
import os
import time
from datetime import datetime

# API URLs
TOP_STORIES_URL = "https://hacker-news.firebaseio.com/v0/topstories.json"
ITEM_URL = "https://hacker-news.firebaseio.com/v0/item/{}.json"

# Header
headers = {"User-Agent": "TrendPulse/1.0"}

# Categories with keywords
categories = {
    "technology": ["ai", "software", "tech", "code", "computer", "data", "cloud", "api", "gpu", "llm"],
    "worldnews": ["war", "government", "country", "president", "election", "climate", "attack", "global"],
    "sports": ["sport", "game", "team", "player", "league", "match", "tournament", "cricket", "football"],
    "science": ["research", "study", "space", "physics", "biology", "discovery", "nasa", "experiment"],
    "entertainment": ["movie", "film", "music", "netflix", "game", "book", "show", "series", "tv"]
}

# Function to assign category
def get_category(title):
    title = title.lower()
    for category in categories:
        for keyword in categories[category]:
            if keyword in title:
                return category
    return None


def main():
    # Step 1: Fetch top stories
    try:
        res = requests.get(TOP_STORIES_URL, headers=headers)
        if res.status_code != 200:
            print("Failed to fetch top stories")
            return
        story_ids = res.json()[:500]
    except Exception as e:
        print("Error:", e)
        return

    collected_posts = []
    category_count = {cat: 0 for cat in categories}

    # Step 2: Fetch each story
    for story_id in story_ids:
        try:
            res = requests.get(ITEM_URL.format(story_id), headers=headers)

            if res.status_code != 200:
                continue

            story = res.json()

            # skip null or incomplete data
            if story is None or "title" not in story:
                continue

            category = get_category(story["title"])

            # skip if no category
            if category is None:
                continue

            # limit 25 per category
            if category_count[category] >= 25:
                continue

            # extract required fields
            post = {
                "post_id": story.get("id"),
                "title": story.get("title"),
                "subreddit": category,
                "score": story.get("score", 0),
                "num_comments": story.get("descendants", 0),
                "author": story.get("by", "unknown"),
                "collected_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            }

            collected_posts.append(post)
            category_count[category] += 1

            # stop when all categories reach 25
            if all(category_count[c] >= 25 for c in categories):
                break

        except Exception as e:
            print("Error fetching story:", story_id)
            continue

    # Sleep 2 seconds per category (requirement)
    for _ in categories:
        time.sleep(2)

    # Step 3: Save JSON file
    if not os.path.exists("data"):
        os.makedirs("data")

    filename = "data/trends_" + datetime.now().strftime("%Y%m%d") + ".json"

    with open(filename, "w", encoding="utf-8") as f:
        json.dump(collected_posts, f, indent=4)

    print("Collected", len(collected_posts), "posts. Saved to", filename)


if __name__ == "__main__":
    main()