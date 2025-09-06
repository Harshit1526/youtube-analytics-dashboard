# 🚀 Deployment Guide

## 📋 Pre-Deployment Checklist

- [x] ✅ `.gitignore` file created
- [x] ✅ `.env` file created with environment variables
- [x] ✅ `requirements.txt` updated with all dependencies
- [x] ✅ Code updated to use environment variables
- [x] ✅ README.md created with project documentation

## 🔧 Environment Variables Setup

Your `.env` file contains:
```env
YOUTUBE_API_KEY=your_api_key_here
DB_NAME=youtube_trending.db
STREAMLIT_SERVER_PORT=8501
STREAMLIT_SERVER_ADDRESS=0.0.0.0
MAX_RESULTS=50
REGION_CODE=IN
```

## 🚀 Deployment Options

### Option 1: Streamlit Cloud (Recommended - FREE)

1. **Push to GitHub:**
   ```bash
   git init
   git add .
   git commit -m "YouTube Trending Analytics Dashboard"
   git remote add origin https://github.com/yourusername/youtube-dashboard.git
   git push -u origin main
   ```

2. **Deploy on Streamlit Cloud:**
   - Go to [share.streamlit.io](https://share.streamlit.io)
   - Sign in with GitHub
   - Click "New app"
   - Select your repository
   - Set main file path: `dashboard_enhanced.py`
   - Click "Deploy"

3. **Configure Secrets:**
   - In Streamlit Cloud dashboard
   - Go to "Settings" → "Secrets"
   - Add your YouTube API key:
   ```toml
   [secrets]
   YOUTUBE_API_KEY = "your_api_key_here"
   ```

### Option 2: Railway (Modern Alternative)

1. **Create railway.json:**
   ```json
   {
     "build": {
       "builder": "NIXPACKS"
     },
     "deploy": {
       "startCommand": "streamlit run dashboard_enhanced.py --server.port=$PORT --server.address=0.0.0.0",
       "healthcheckPath": "/"
     }
   }
   ```

2. **Deploy:**
   - Go to [railway.app](https://railway.app)
   - Connect GitHub
   - Select your repository
   - Add environment variables
   - Deploy

### Option 3: Render (Free Tier Available)

1. **Create render.yaml:**
   ```yaml
   services:
     - type: web
       name: youtube-dashboard
       env: python
       buildCommand: pip install -r requirements.txt
       startCommand: streamlit run dashboard_enhanced.py --server.port=$PORT --server.address=0.0.0.0
   ```

2. **Deploy:**
   - Go to [render.com](https://render.com)
   - Connect GitHub
   - Create new Web Service
   - Select your repository
   - Configure environment variables

## 🔐 Security Notes

- ✅ API keys are now in `.env` file (excluded from git)
- ✅ Database files are excluded from version control
- ✅ Sensitive data is protected
- ✅ Environment variables are properly configured

## 📝 Post-Deployment

1. **Test your deployed application**
2. **Verify all features work correctly**
3. **Check data collection functionality**
4. **Test export features**
5. **Monitor performance**

## 🆘 Troubleshooting

### Common Issues:
- **API Key not working**: Check environment variables
- **Database errors**: Ensure SQLite is supported
- **Import errors**: Verify all dependencies in requirements.txt
- **Port issues**: Use `$PORT` environment variable

### Support:
- Check deployment platform documentation
- Verify environment variable configuration
- Test locally before deploying
