import streamlit as st
import sqlite3
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from wordcloud import WordCloud
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime, timedelta
import base64
from io import BytesIO
import os

# Page configuration
st.set_page_config(
    page_title="📊 YouTube Trending Analytics Dashboard",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        color: #FF0000;
        text-align: center;
        margin-bottom: 2rem;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
    }
    .metric-card {
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        padding: 1rem;
        border-radius: 10px;
        color: white;
        text-align: center;
        margin: 0.5rem 0;
    }
    .sidebar .sidebar-content {
        background: linear-gradient(180deg, #667eea 0%, #764ba2 100%);
    }
    .stSelectbox > div > div {
        background-color: #f0f2f6;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'videos_data' not in st.session_state:
    st.session_state.videos_data = pd.DataFrame()

def get_sample_data():
    """Get sample data for demonstration"""
    sample_data = [
        {
            'video_id': 'sample_001',
            'title': 'Amazing Tech Review - Latest Smartphone 2024',
            'channel': 'TechReviewer',
            'published_at': pd.to_datetime('2024-01-15T10:30:00Z'),
            'view_count': 1250000,
            'like_count': 45000,
            'comment_count': 3200,
            'duration': 'PT12M30S',
            'category': 'Science & Technology',
            'thumbnail_url': 'https://via.placeholder.com/320x180',
            'description': 'In-depth review of the latest smartphone with amazing features...',
            'engagement_score': 3.6,
            'collected_at': pd.to_datetime('now')
        },
        {
            'video_id': 'sample_002',
            'title': 'Cooking Masterclass - Perfect Pasta Recipe',
            'channel': 'ChefMaster',
            'published_at': pd.to_datetime('2024-01-14T15:45:00Z'),
            'view_count': 890000,
            'like_count': 67000,
            'comment_count': 8900,
            'duration': 'PT8M45S',
            'category': 'Howto & Style',
            'thumbnail_url': 'https://via.placeholder.com/320x180',
            'description': 'Learn to make the perfect pasta with this step-by-step guide...',
            'engagement_score': 7.6,
            'collected_at': pd.to_datetime('now')
        },
        {
            'video_id': 'sample_003',
            'title': 'Gaming Highlights - Epic Moments Compilation',
            'channel': 'GamePro',
            'published_at': pd.to_datetime('2024-01-13T20:15:00Z'),
            'view_count': 2100000,
            'like_count': 89000,
            'comment_count': 12000,
            'duration': 'PT15M20S',
            'category': 'Gaming',
            'thumbnail_url': 'https://via.placeholder.com/320x180',
            'description': 'Best gaming moments from this week - epic plays and fails...',
            'engagement_score': 4.8,
            'collected_at': pd.to_datetime('now')
        },
        {
            'video_id': 'sample_004',
            'title': 'Music Video - New Hit Song 2024',
            'channel': 'MusicArtist',
            'published_at': pd.to_datetime('2024-01-12T12:00:00Z'),
            'view_count': 5600000,
            'like_count': 234000,
            'comment_count': 45000,
            'duration': 'PT3M45S',
            'category': 'Music',
            'thumbnail_url': 'https://via.placeholder.com/320x180',
            'description': 'Official music video for the latest hit song...',
            'engagement_score': 4.2,
            'collected_at': pd.to_datetime('now')
        },
        {
            'video_id': 'sample_005',
            'title': 'Travel Vlog - Beautiful Beach Destination',
            'channel': 'TravelExplorer',
            'published_at': pd.to_datetime('2024-01-11T09:30:00Z'),
            'view_count': 780000,
            'like_count': 34000,
            'comment_count': 2100,
            'duration': 'PT10M15S',
            'category': 'Travel & Events',
            'thumbnail_url': 'https://via.placeholder.com/320x180',
            'description': 'Exploring the most beautiful beach destination...',
            'engagement_score': 4.4,
            'collected_at': pd.to_datetime('now')
        },
        {
            'video_id': 'sample_006',
            'title': 'Fitness Workout - 30 Minute Cardio',
            'channel': 'FitnessGuru',
            'published_at': pd.to_datetime('2024-01-10T07:00:00Z'),
            'view_count': 450000,
            'like_count': 28000,
            'comment_count': 1800,
            'duration': 'PT30M00S',
            'category': 'Howto & Style',
            'thumbnail_url': 'https://via.placeholder.com/320x180',
            'description': 'High intensity cardio workout for all fitness levels...',
            'engagement_score': 6.2,
            'collected_at': pd.to_datetime('now')
        },
        {
            'video_id': 'sample_007',
            'title': 'Comedy Skit - Office Life Funny Moments',
            'channel': 'ComedyCentral',
            'published_at': pd.to_datetime('2024-01-09T18:45:00Z'),
            'view_count': 1200000,
            'like_count': 95000,
            'comment_count': 8500,
            'duration': 'PT5M30S',
            'category': 'Entertainment',
            'thumbnail_url': 'https://via.placeholder.com/320x180',
            'description': 'Funny office moments compilation that will make you laugh...',
            'engagement_score': 7.9,
            'collected_at': pd.to_datetime('now')
        },
        {
            'video_id': 'sample_008',
            'title': 'Educational - Learn Python Programming',
            'channel': 'CodeAcademy',
            'published_at': pd.to_datetime('2024-01-08T14:20:00Z'),
            'view_count': 680000,
            'like_count': 42000,
            'comment_count': 3200,
            'duration': 'PT25M15S',
            'category': 'Education',
            'thumbnail_url': 'https://via.placeholder.com/320x180',
            'description': 'Complete Python tutorial for beginners - start coding today...',
            'engagement_score': 6.2,
            'collected_at': pd.to_datetime('now')
        }
    ]
    return pd.DataFrame(sample_data)

def collect_real_data():
    """Collect real trending videos data"""
    with st.spinner("Collecting trending videos from YouTube API..."):
        try:
            # Try to get API key from Streamlit secrets or environment
            try:
                api_key = st.secrets["YOUTUBE_API_KEY"]
            except:
                api_key = os.getenv("YOUTUBE_API_KEY")
            
            if not api_key:
                st.error("❌ YouTube API key not found. Please add it to Streamlit secrets.")
                return
            
            import requests
            
            # Fetch data from YouTube API
            url = "https://www.googleapis.com/youtube/v3/videos"
            params = {
                "part": "snippet,statistics,contentDetails",
                "chart": "mostPopular",
                "maxResults": 20,
                "regionCode": "IN",
                "key": api_key
            }
            
            response = requests.get(url, params=params)
            data = response.json()
            
            if 'items' not in data:
                st.error("❌ No data received from YouTube API")
                if 'error' in data:
                    st.error(f"API Error: {data['error']}")
                return
            
            # Convert to DataFrame
            videos = []
            for item in data['items']:
                snippet = item['snippet']
                stats = item['statistics']
                
                view_count = int(stats.get('viewCount', 0))
                like_count = int(stats.get('likeCount', 0))
                comment_count = int(stats.get('commentCount', 0))
                
                # Calculate engagement score
                engagement_score = (like_count + comment_count * 2) / view_count * 100 if view_count > 0 else 0
                
                videos.append({
                    'video_id': item['id'],
                    'title': snippet['title'],
                    'channel': snippet['channelTitle'],
                    'published_at': pd.to_datetime(snippet['publishedAt']),
                    'view_count': view_count,
                    'like_count': like_count,
                    'comment_count': comment_count,
                    'duration': item.get('contentDetails', {}).get('duration', ''),
                    'category': 'Unknown',  # Would need additional API call for category
                    'thumbnail_url': snippet.get('thumbnails', {}).get('high', {}).get('url', ''),
                    'description': snippet.get('description', '')[:500],
                    'engagement_score': round(engagement_score, 2),
                    'collected_at': pd.to_datetime('now')
                })
            
            # Store in session state
            st.session_state.videos_data = pd.DataFrame(videos)
            st.success(f"✅ Successfully collected {len(videos)} trending videos!")
            
        except Exception as e:
            st.error(f"❌ Error collecting data: {str(e)}")

def create_sample_data():
    """Create sample data for demonstration"""
    with st.spinner("Creating sample data..."):
        try:
            # Store sample data in session state
            st.session_state.videos_data = get_sample_data()
            st.success(f"✅ Created {len(st.session_state.videos_data)} sample videos!")
            
        except Exception as e:
            st.error(f"❌ Error creating sample data: {str(e)}")

def load_data():
    """Load data from session state"""
    return st.session_state.videos_data

def format_number(num):
    """Format large numbers with K, M, B suffixes"""
    if num >= 1e9:
        return f"{num/1e9:.1f}B"
    elif num >= 1e6:
        return f"{num/1e6:.1f}M"
    elif num >= 1e3:
        return f"{num/1e3:.1f}K"
    else:
        return str(num)

def create_download_link(df, filename):
    """Create download link for CSV"""
    csv = df.to_csv(index=False)
    b64 = base64.b64encode(csv.encode()).decode()
    href = f'<a href="data:file/csv;base64,{b64}" download="{filename}">📥 Download CSV</a>'
    return href

def main():
    # Header
    st.markdown('<h1 class="main-header">📊 YouTube Trending Analytics Dashboard</h1>', unsafe_allow_html=True)
    
    # Load data
    df = load_data()
    
    if df.empty:
        st.error("❌ No data found. Please collect trending videos first.")
        
        # Add data collection buttons
        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            if st.button("🔄 Collect Trending Videos", type="primary", use_container_width=True):
                collect_real_data()
                st.rerun()
        
        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            if st.button("🎭 Create Sample Data", help="Create sample data for demonstration"):
                create_sample_data()
                st.rerun()
        
        st.info("💡 **Tip**: Click 'Collect Trending Videos' to get real data, or 'Create Sample Data' for demonstration.")
        return
    
    # Sidebar
    st.sidebar.markdown("## 🔍 Filters & Controls")
    
    # Data refresh button
    if st.sidebar.button("🔄 Refresh Data", help="Collect fresh trending videos data"):
        collect_real_data()
        st.rerun()
    
    # Date filter
    date_range = st.sidebar.date_input(
        "📅 Date Range",
        value=(df['published_at'].min().date(), df['published_at'].max().date()),
        min_value=df['published_at'].min().date(),
        max_value=df['published_at'].max().date()
    )
    
    # Channel filter
    all_channels = ['All'] + sorted(df['channel'].unique().tolist())
    selected_channels = st.sidebar.multiselect(
        "📺 Channels",
        all_channels,
        default=['All']
    )
    
    # Category filter
    categories = ['All'] + sorted([cat for cat in df['category'].unique().tolist() if cat is not None])
    selected_category = st.sidebar.selectbox("🎭 Category", categories)
    
    # View count filter
    min_views = st.sidebar.number_input("👀 Min Views", min_value=0, value=0)
    max_views = st.sidebar.number_input("👀 Max Views", min_value=min_views, value=int(df['view_count'].max()))
    
    # Engagement filter
    min_engagement = st.sidebar.slider("💬 Min Engagement Score", 0.0, float(df['engagement_score'].max()), 0.0)
    
    # Apply filters
    filtered_df = df.copy()
    
    if len(date_range) == 2:
        filtered_df = filtered_df[
            (filtered_df['published_at'].dt.date >= date_range[0]) &
            (filtered_df['published_at'].dt.date <= date_range[1])
        ]
    
    if 'All' not in selected_channels:
        filtered_df = filtered_df[filtered_df['channel'].isin(selected_channels)]
    
    if selected_category != 'All':
        filtered_df = filtered_df[filtered_df['category'] == selected_category]
    
    filtered_df = filtered_df[
        (filtered_df['view_count'] >= min_views) &
        (filtered_df['view_count'] <= max_views) &
        (filtered_df['engagement_score'] >= min_engagement)
    ]
    
    # Main content
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("📹 Total Videos", len(filtered_df))
    
    with col2:
        total_views = filtered_df['view_count'].sum()
        st.metric("👀 Total Views", format_number(total_views))
    
    with col3:
        avg_engagement = filtered_df['engagement_score'].mean()
        st.metric("💬 Avg Engagement", f"{avg_engagement:.2f}%")
    
    with col4:
        unique_channels = filtered_df['channel'].nunique()
        st.metric("📺 Unique Channels", unique_channels)
    
    # Charts section
    st.markdown("---")
    st.markdown("## 📈 Analytics & Visualizations")
    
    # Create tabs for different visualizations
    tab1, tab2, tab3, tab4, tab5 = st.tabs(["📊 Overview", "📈 Trends", "🏆 Top Performers", "🎭 Categories", "☁️ Word Analysis"])
    
    with tab1:
        col1, col2 = st.columns(2)
        
        with col1:
            # Top channels by views
            channel_views = filtered_df.groupby('channel')['view_count'].sum().sort_values(ascending=False).head(10)
            fig1 = px.bar(
                x=channel_views.values,
                y=channel_views.index,
                orientation='h',
                title="🏆 Top Channels by Total Views",
                labels={'x': 'Total Views', 'y': 'Channel'},
                color=channel_views.values,
                color_continuous_scale='viridis'
            )
            fig1.update_layout(height=400)
            st.plotly_chart(fig1, use_container_width=True)
        
        with col2:
            # Engagement vs Views scatter plot
            fig2 = px.scatter(
                filtered_df,
                x='view_count',
                y='engagement_score',
                color='category',
                size='like_count',
                hover_data=['title', 'channel'],
                title="💬 Engagement vs Views",
                labels={'view_count': 'Views', 'engagement_score': 'Engagement Score (%)'}
            )
            fig2.update_layout(height=400)
            st.plotly_chart(fig2, use_container_width=True)
    
    with tab2:
        col1, col2 = st.columns(2)
        
        with col1:
            # Views distribution
            fig3 = px.histogram(
                filtered_df,
                x='view_count',
                nbins=20,
                title="📊 Views Distribution",
                labels={'view_count': 'Views', 'count': 'Number of Videos'}
            )
            st.plotly_chart(fig3, use_container_width=True)
        
        with col2:
            # Engagement distribution
            fig4 = px.histogram(
                filtered_df,
                x='engagement_score',
                nbins=20,
                title="💬 Engagement Score Distribution",
                labels={'engagement_score': 'Engagement Score (%)', 'count': 'Number of Videos'}
            )
            st.plotly_chart(fig4, use_container_width=True)
    
    with tab3:
        col1, col2 = st.columns(2)
        
        with col1:
            # Top videos by views
            top_videos = filtered_df.nlargest(10, 'view_count')[['title', 'channel', 'view_count', 'engagement_score']]
            st.markdown("### 🥇 Top Videos by Views")
            for idx, row in top_videos.iterrows():
                st.markdown(f"**{row['title'][:50]}...**")
                st.markdown(f"📺 {row['channel']} | 👀 {format_number(row['view_count'])} | 💬 {row['engagement_score']:.2f}%")
                st.markdown("---")
        
        with col2:
            # Top videos by engagement
            top_engagement = filtered_df.nlargest(10, 'engagement_score')[['title', 'channel', 'view_count', 'engagement_score']]
            st.markdown("### 💬 Top Videos by Engagement")
            for idx, row in top_engagement.iterrows():
                st.markdown(f"**{row['title'][:50]}...**")
                st.markdown(f"📺 {row['channel']} | 👀 {format_number(row['view_count'])} | 💬 {row['engagement_score']:.2f}%")
                st.markdown("---")
    
    with tab4:
        col1, col2 = st.columns(2)
        
        with col1:
            # Category distribution
            category_counts = filtered_df['category'].value_counts().dropna()
            if not category_counts.empty:
                fig5 = px.pie(
                    values=category_counts.values,
                    names=category_counts.index,
                    title="🎭 Video Categories Distribution"
                )
                st.plotly_chart(fig5, use_container_width=True)
            else:
                st.info("No category data available for visualization.")
        
        with col2:
            # Category performance
            category_performance = filtered_df.groupby('category').agg({
                'view_count': 'mean',
                'engagement_score': 'mean'
            }).round(2).dropna()
            
            if not category_performance.empty:
                fig6 = px.scatter(
                    category_performance,
                    x='view_count',
                    y='engagement_score',
                    text=category_performance.index,
                    title="🎭 Category Performance",
                    labels={'view_count': 'Avg Views', 'engagement_score': 'Avg Engagement (%)'}
                )
                fig6.update_traces(textposition="top center")
                st.plotly_chart(fig6, use_container_width=True)
            else:
                st.info("No category performance data available.")
    
    with tab5:
        col1, col2 = st.columns(2)
        
        with col1:
            # Word cloud
            st.markdown("### ☁️ Word Cloud - Video Titles")
            text = " ".join(title for title in filtered_df["title"])
            if text.strip():
                wordcloud = WordCloud(
                    width=800, 
                    height=400, 
                    background_color="white",
                    colormap="viridis",
                    max_words=100
                ).generate(text)
                
                fig, ax = plt.subplots(figsize=(10, 5))
                ax.imshow(wordcloud, interpolation="bilinear")
                ax.axis("off")
                st.pyplot(fig)
            else:
                st.info("No titles to generate word cloud.")
        
        with col2:
            # Channel word cloud
            st.markdown("### ☁️ Word Cloud - Channel Names")
            channel_text = " ".join(channel for channel in filtered_df["channel"])
            if channel_text.strip():
                wordcloud2 = WordCloud(
                    width=800, 
                    height=400, 
                    background_color="white",
                    colormap="plasma",
                    max_words=50
                ).generate(channel_text)
                
                fig2, ax2 = plt.subplots(figsize=(10, 5))
                ax2.imshow(wordcloud2, interpolation="bilinear")
                ax2.axis("off")
                st.pyplot(fig2)
            else:
                st.info("No channel names to generate word cloud.")
    
    # Data table section
    st.markdown("---")
    st.markdown("## 📋 Detailed Data")
    
    # Search functionality
    search_term = st.text_input("🔍 Search in titles:", "")
    if search_term:
        filtered_df = filtered_df[filtered_df['title'].str.contains(search_term, case=False, na=False)]
    
    # Display data with thumbnails
    display_cols = ['thumbnail_url', 'title', 'channel', 'category', 'view_count', 'like_count', 'comment_count', 'engagement_score', 'published_at']
    
    # Create a custom display
    for idx, row in filtered_df.iterrows():
        col1, col2 = st.columns([1, 4])
        
        with col1:
            if row['thumbnail_url']:
                st.image(row['thumbnail_url'], width=120)
            else:
                st.markdown("🖼️ No thumbnail")
        
        with col2:
            st.markdown(f"### {row['title']}")
            st.markdown(f"**📺 Channel:** {row['channel']} | **🎭 Category:** {row['category']}")
            st.markdown(f"**👀 Views:** {format_number(row['view_count'])} | **👍 Likes:** {format_number(row['like_count'])} | **💬 Comments:** {format_number(row['comment_count'])}")
            st.markdown(f"**💬 Engagement:** {row['engagement_score']:.2f}% | **📅 Published:** {row['published_at'].strftime('%Y-%m-%d %H:%M')}")
            st.markdown("---")
    
    # Export section
    st.markdown("---")
    st.markdown("## 📥 Export Data")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown(create_download_link(filtered_df, "youtube_trending_filtered.csv"), unsafe_allow_html=True)
    
    with col2:
        # Summary statistics
        summary_stats = {
            'Metric': ['Total Videos', 'Total Views', 'Total Likes', 'Total Comments', 'Avg Engagement', 'Unique Channels'],
            'Value': [
                len(filtered_df),
                format_number(filtered_df['view_count'].sum()),
                format_number(filtered_df['like_count'].sum()),
                format_number(filtered_df['comment_count'].sum()),
                f"{filtered_df['engagement_score'].mean():.2f}%",
                filtered_df['channel'].nunique()
            ]
        }
        summary_df = pd.DataFrame(summary_stats)
        st.markdown(create_download_link(summary_df, "summary_statistics.csv"), unsafe_allow_html=True)
    
    with col3:
        # Channel performance
        channel_performance = filtered_df.groupby('channel').agg({
            'view_count': ['sum', 'mean'],
            'engagement_score': 'mean',
            'title': 'count'
        }).round(2)
        channel_performance.columns = ['Total_Views', 'Avg_Views', 'Avg_Engagement', 'Video_Count']
        channel_performance = channel_performance.reset_index()
        st.markdown(create_download_link(channel_performance, "channel_performance.csv"), unsafe_allow_html=True)

if __name__ == "__main__":
    main()
