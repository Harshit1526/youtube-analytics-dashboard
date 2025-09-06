# 📊 YouTube Trending Analytics Dashboard

A comprehensive analytics dashboard for YouTube trending videos with advanced visualizations, filtering, and export capabilities.

## 🚀 Features

### 📈 **Advanced Analytics**
- **Interactive Charts**: Bar charts, scatter plots, histograms, and pie charts
- **Real-time Metrics**: Total views, engagement scores, channel counts
- **Trend Analysis**: Views and engagement distribution analysis
- **Performance Comparison**: Channel vs channel, video vs video comparisons

### 🔍 **Smart Filtering**
- **Date Range Filter**: Analyze trends over specific time periods
- **Channel Filter**: Focus on specific channels or channel groups
- **Category Filter**: Filter by video categories (Music, Gaming, Entertainment, etc.)
- **View Count Range**: Filter by view count ranges
- **Engagement Score**: Filter by engagement performance
- **Text Search**: Search within video titles

### 📊 **Visualizations**
- **Top Performers**: Top videos by views and engagement
- **Channel Analytics**: Channel performance metrics and rankings
- **Category Analysis**: Category distribution and performance
- **Word Clouds**: Visual analysis of trending topics and channel names
- **Scatter Plots**: Engagement vs views correlation analysis

### 📥 **Export Features**
- **CSV Export**: Export filtered data, summary statistics, and channel performance
- **Multiple Formats**: Different export options for various use cases
- **Summary Reports**: Automated summary statistics generation

### 🎨 **Enhanced UI/UX**
- **Modern Design**: Beautiful gradient themes and responsive layout
- **Tabbed Interface**: Organized sections for different analytics
- **Interactive Elements**: Hover effects, tooltips, and dynamic updates
- **Mobile Responsive**: Works on desktop, tablet, and mobile devices

## 🛠️ Installation & Setup

### Prerequisites
- Python 3.8+
- YouTube Data API v3 key

### Installation
```bash
# Clone or download the project
cd Youtube

# Install dependencies
pip install -r requirements.txt

# Run data collection
python main.py

# Launch enhanced dashboard
streamlit run dashboard_enhanced.py
```

## 📋 Usage

### 1. **Data Collection**
```bash
python main.py
```
- Fetches trending videos from YouTube API
- Collects 50 videos with enhanced metadata
- Calculates engagement scores automatically
- Stores data in SQLite database

### 2. **Dashboard Access**
```bash
streamlit run dashboard_enhanced.py
```
- Opens at `http://localhost:8501`
- Interactive web interface
- Real-time data visualization

### 3. **Data Analysis**
- Use sidebar filters to narrow down data
- Explore different tabs for various analytics
- Export data for further analysis
- Generate reports and insights

## 📊 Data Schema

The enhanced database includes:
- **Basic Info**: Video ID, title, channel, publish date
- **Metrics**: View count, like count, comment count
- **Enhanced Data**: Duration, category, thumbnail URL, description
- **Calculated Fields**: Engagement score, collection timestamp

## 🎯 Key Metrics

### **Engagement Score**
Calculated as: `(likes + comments × 2) / views × 100`
- Higher score = better audience engagement
- Helps identify viral potential
- Useful for content strategy

### **Performance Indicators**
- **Views**: Total view count
- **Engagement**: Likes and comments ratio
- **Channel Performance**: Average metrics per channel
- **Category Trends**: Performance by content category

## 🔧 Configuration

### API Key Setup
1. Get YouTube Data API v3 key from Google Cloud Console
2. Replace the API key in `main.py`
3. Ensure API quotas are sufficient

### Customization
- Modify `regionCode` in `main.py` for different regions
- Adjust `maxResults` for more/fewer videos
- Customize engagement score calculation
- Add new visualization types

## 📈 Advanced Features

### **Time-based Analysis**
- Track trends over time
- Identify peak performance periods
- Analyze seasonal patterns

### **Comparative Analytics**
- Channel performance benchmarking
- Category performance comparison
- Video-to-video analysis

### **Export Capabilities**
- Filtered data export
- Summary statistics
- Channel performance reports
- Custom date range exports

## 🚀 Future Enhancements

Potential additions:
- **Real-time Updates**: Automatic data refresh
- **Predictive Analytics**: Trend forecasting
- **Social Media Integration**: Cross-platform analysis
- **Mobile App**: Native mobile application
- **API Endpoints**: REST API for data access
- **Automated Reports**: Scheduled report generation

## 📝 Notes

- Data is collected from YouTube's trending videos API
- Engagement scores are calculated automatically
- All visualizations are interactive and responsive
- Export functionality supports multiple formats
- Dashboard is optimized for performance with caching

## 🤝 Contributing

Feel free to contribute by:
- Adding new visualization types
- Improving the UI/UX
- Adding new metrics and analytics
- Enhancing export functionality
- Optimizing performance

## 📄 License

This project is open source and available under the MIT License.
