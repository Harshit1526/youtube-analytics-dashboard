#!/usr/bin/env python3
"""
Test script to verify dashboard functionality
"""

import sqlite3
import pandas as pd

DB_NAME = "youtube_trending.db"

def test_database():
    """Test database functionality"""
    try:
        conn = sqlite3.connect(DB_NAME)
        cursor = conn.cursor()
        
        # Check if table exists
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='trending_videos'")
        table_exists = cursor.fetchone()
        
        if table_exists:
            # Check data
            cursor.execute("SELECT COUNT(*) FROM trending_videos")
            count = cursor.fetchone()[0]
            print(f"✅ Database exists with {count} videos")
            
            # Show sample data
            cursor.execute("SELECT title, channel, view_count FROM trending_videos LIMIT 3")
            samples = cursor.fetchall()
            print("Sample data:")
            for sample in samples:
                print(f"  - {sample[0][:50]}... | {sample[1]} | {sample[2]:,} views")
        else:
            print("❌ Table 'trending_videos' does not exist")
        
        conn.close()
        return True
        
    except Exception as e:
        print(f"❌ Database error: {e}")
        return False

if __name__ == "__main__":
    print("🧪 Testing dashboard database...")
    test_database()
