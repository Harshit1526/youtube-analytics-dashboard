#!/usr/bin/env python3
"""
Simple data collection script for YouTube trending videos.
This script can be run independently to collect data.
"""

import os
import sys
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Add current directory to path to import main module
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

try:
    from main import create_table, fetch_trending_videos, save_to_db
    
    def collect_data():
        """Collect trending videos data"""
        print("🔄 Starting data collection...")
        
        # Create table
        create_table()
        print("✅ Database table created/verified")
        
        # Fetch data
        print("📡 Fetching trending videos from YouTube API...")
        data = fetch_trending_videos()
        
        if 'items' not in data:
            print("❌ No data received from YouTube API")
            if 'error' in data:
                print(f"Error: {data['error']}")
            return False
        
        # Save to database
        print(f"💾 Saving {len(data['items'])} videos to database...")
        save_to_db(data)
        
        print("✅ Data collection completed successfully!")
        return True
    
    if __name__ == "__main__":
        success = collect_data()
        if not success:
            sys.exit(1)
            
except ImportError as e:
    print(f"❌ Import error: {e}")
    print("Make sure main.py is in the same directory")
    sys.exit(1)
except Exception as e:
    print(f"❌ Error: {e}")
    sys.exit(1)
