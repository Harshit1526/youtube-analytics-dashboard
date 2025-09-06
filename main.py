import requests
import sqlite3
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

API_KEY = os.getenv("YOUTUBE_API_KEY")
DB_NAME = os.getenv("DB_NAME")
MAX_RESULTS = int(os.getenv("MAX_RESULTS", "50"))
REGION_CODE = os.getenv("REGION_CODE", "IN")

# Ensure database table with correct schema
def create_table():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS trending_videos (
            video_id TEXT PRIMARY KEY,
            title TEXT,
            channel TEXT,
            published_at TEXT,
            view_count INTEGER,
            like_count INTEGER,
            comment_count INTEGER,
            duration TEXT,
            category TEXT,
            thumbnail_url TEXT,
            description TEXT,
            engagement_score REAL,
            collected_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    conn.commit()
    conn.close()

def fetch_trending_videos():
    url = f"https://www.googleapis.com/youtube/v3/videos"
    params = {
        "part": "snippet,statistics,contentDetails",
        "chart": "mostPopular",
        "maxResults": MAX_RESULTS,
        "regionCode": REGION_CODE,
        "key": API_KEY
    }
    response = requests.get(url, params=params)
    return response.json()

def get_category_name(category_id):
    """Get category name from category ID"""
    categories = {
        "1": "Film & Animation", "2": "Autos & Vehicles", "10": "Music",
        "15": "Pets & Animals", "17": "Sports", "18": "Short Movies",
        "19": "Travel & Events", "20": "Gaming", "21": "Videoblogging",
        "22": "People & Blogs", "23": "Comedy", "24": "Entertainment",
        "25": "News & Politics", "26": "Howto & Style", "27": "Education",
        "28": "Science & Technology", "29": "Nonprofits & Activism"
    }
    return categories.get(str(category_id), "Unknown")

def calculate_engagement_score(view_count, like_count, comment_count):
    """Calculate engagement score based on likes and comments per view"""
    if view_count == 0:
        return 0
    engagement = (like_count + comment_count * 2) / view_count * 100
    return round(engagement, 2)

def save_to_db(videos):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    for item in videos.get("items", []):
        snippet = item["snippet"]
        stats = item["statistics"]
        content_details = item.get("contentDetails", {})
        
        # Extract additional data
        view_count = int(stats.get("viewCount", 0))
        like_count = int(stats.get("likeCount", 0))
        comment_count = int(stats.get("commentCount", 0))
        
        # Calculate engagement score
        engagement_score = calculate_engagement_score(view_count, like_count, comment_count)
        
        # Get category name
        category_id = snippet.get("categoryId", "Unknown")
        category_name = get_category_name(category_id)
        
        # Get thumbnail URL
        thumbnails = snippet.get("thumbnails", {})
        thumbnail_url = thumbnails.get("high", {}).get("url", "") if thumbnails else ""
        
        # Get description (truncated)
        description = snippet.get("description", "")[:500]  # Limit to 500 chars
        
        # Get duration
        duration = content_details.get("duration", "")

        cursor.execute("""
            INSERT OR REPLACE INTO trending_videos 
            (video_id, title, channel, published_at, view_count, like_count, comment_count,
             duration, category, thumbnail_url, description, engagement_score)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            item["id"],
            snippet["title"],
            snippet["channelTitle"],
            snippet["publishedAt"],
            view_count,
            like_count,
            comment_count,
            duration,
            category_name,
            thumbnail_url,
            description,
            engagement_score
        ))
    conn.commit()
    conn.close()

if __name__ == "__main__":
    create_table()
    data = fetch_trending_videos()
    save_to_db(data)
    print("YouTube trending videos saved to database.")
