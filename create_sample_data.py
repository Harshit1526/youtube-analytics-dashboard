#!/usr/bin/env python3
"""
Create sample data for demonstration purposes.
This is useful when the YouTube API is not available or for testing.
"""

import sqlite3
import pandas as pd
from datetime import datetime, timedelta
import random

DB_NAME = "youtube_trending.db"

def create_sample_data():
    """Create sample trending videos data"""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    
    # Create table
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
    
    # Sample data
    sample_videos = [
        {
            'video_id': 'sample_001',
            'title': 'Amazing Tech Review - Latest Smartphone 2024',
            'channel': 'TechReviewer',
            'published_at': (datetime.now() - timedelta(days=1)).isoformat(),
            'view_count': 1250000,
            'like_count': 45000,
            'comment_count': 3200,
            'duration': 'PT12M30S',
            'category': 'Science & Technology',
            'thumbnail_url': 'https://via.placeholder.com/320x180',
            'description': 'In-depth review of the latest smartphone with amazing features...',
            'engagement_score': 3.6
        },
        {
            'video_id': 'sample_002',
            'title': 'Cooking Masterclass - Perfect Pasta Recipe',
            'channel': 'ChefMaster',
            'published_at': (datetime.now() - timedelta(days=2)).isoformat(),
            'view_count': 890000,
            'like_count': 67000,
            'comment_count': 8900,
            'duration': 'PT8M45S',
            'category': 'Howto & Style',
            'thumbnail_url': 'https://via.placeholder.com/320x180',
            'description': 'Learn to make the perfect pasta with this step-by-step guide...',
            'engagement_score': 7.6
        },
        {
            'video_id': 'sample_003',
            'title': 'Gaming Highlights - Epic Moments Compilation',
            'channel': 'GamePro',
            'published_at': (datetime.now() - timedelta(days=3)).isoformat(),
            'view_count': 2100000,
            'like_count': 89000,
            'comment_count': 12000,
            'duration': 'PT15M20S',
            'category': 'Gaming',
            'thumbnail_url': 'https://via.placeholder.com/320x180',
            'description': 'Best gaming moments from this week - epic plays and fails...',
            'engagement_score': 4.8
        },
        {
            'video_id': 'sample_004',
            'title': 'Music Video - New Hit Song 2024',
            'channel': 'MusicArtist',
            'published_at': (datetime.now() - timedelta(days=4)).isoformat(),
            'view_count': 5600000,
            'like_count': 234000,
            'comment_count': 45000,
            'duration': 'PT3M45S',
            'category': 'Music',
            'thumbnail_url': 'https://via.placeholder.com/320x180',
            'description': 'Official music video for the latest hit song...',
            'engagement_score': 4.2
        },
        {
            'video_id': 'sample_005',
            'title': 'Travel Vlog - Beautiful Beach Destination',
            'channel': 'TravelExplorer',
            'published_at': (datetime.now() - timedelta(days=5)).isoformat(),
            'view_count': 780000,
            'like_count': 34000,
            'comment_count': 2100,
            'duration': 'PT10M15S',
            'category': 'Travel & Events',
            'thumbnail_url': 'https://via.placeholder.com/320x180',
            'description': 'Exploring the most beautiful beach destination...',
            'engagement_score': 4.4
        }
    ]
    
    # Insert sample data
    for video in sample_videos:
        cursor.execute("""
            INSERT OR REPLACE INTO trending_videos 
            (video_id, title, channel, published_at, view_count, like_count, comment_count,
             duration, category, thumbnail_url, description, engagement_score)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            video['video_id'],
            video['title'],
            video['channel'],
            video['published_at'],
            video['view_count'],
            video['like_count'],
            video['comment_count'],
            video['duration'],
            video['category'],
            video['thumbnail_url'],
            video['description'],
            video['engagement_score']
        ))
    
    conn.commit()
    conn.close()
    print("✅ Sample data created successfully!")
    print(f"📊 Created {len(sample_videos)} sample videos")

if __name__ == "__main__":
    create_sample_data()
