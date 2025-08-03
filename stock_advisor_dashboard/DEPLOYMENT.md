# 🚀 Deployment Guide - Shubh's Stock Agent

## 🌐 Multiple Deployment Options

### Option 1: Streamlit Cloud (Recommended - Free)

1. **Create a GitHub Repository**
   ```bash
   # Initialize git repository
   git init
   git add .
   git commit -m "Initial commit: Shubh's Stock Agent Dashboard"
   
   # Create a new repository on GitHub and push
   git remote add origin https://github.com/YOUR_USERNAME/stock-advisor-dashboard.git
   git branch -M main
   git push -u origin main
   ```

2. **Deploy to Streamlit Cloud**
   - Go to [share.streamlit.io](https://share.streamlit.io)
   - Sign in with GitHub
   - Click "New app"
   - Select your repository: `YOUR_USERNAME/stock-advisor-dashboard`
   - Set the file path: `app.py`
   - Click "Deploy"

3. **Your app will be live at:**
   ```
   https://YOUR_APP_NAME-YOUR_USERNAME.streamlit.app
   ```

### Option 2: Heroku (Free Tier Discontinued)

1. **Create Procfile**
   ```bash
   echo "web: streamlit run app.py --server.port=\$PORT --server.address=0.0.0.0" > Procfile
   ```

2. **Deploy to Heroku**
   ```bash
   # Install Heroku CLI
   # Create app
   heroku create your-app-name
   
   # Deploy
   git push heroku main
   ```

### Option 3: Railway (Free Tier Available)

1. **Connect to Railway**
   - Go to [railway.app](https://railway.app)
   - Sign in with GitHub
   - Click "New Project"
   - Select "Deploy from GitHub repo"
   - Choose your repository

2. **Configure Environment**
   - Add environment variable: `PORT=8501`
   - Railway will automatically detect Python and install dependencies

### Option 4: Local Network Sharing

1. **Run locally and share on network**
   ```bash
   streamlit run app.py --server.address=0.0.0.0 --server.port=8501
   ```

2. **Share your local IP**
   ```
   http://YOUR_LOCAL_IP:8501
   ```

## 📋 Quick Deployment Steps

### For Streamlit Cloud (Easiest):

1. **Prepare your files:**
   ```bash
   # Make sure all files are in the repository
   ls -la
   ```

2. **Create GitHub repository:**
   - Go to GitHub.com
   - Click "New repository"
   - Name it: `stock-advisor-dashboard`
   - Make it public
   - Don't initialize with README

3. **Push to GitHub:**
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git branch -M main
   git remote add origin https://github.com/YOUR_USERNAME/stock-advisor-dashboard.git
   git push -u origin main
   ```

4. **Deploy to Streamlit Cloud:**
   - Visit [share.streamlit.io](https://share.streamlit.io)
   - Sign in with GitHub
   - Click "New app"
   - Repository: `YOUR_USERNAME/stock-advisor-dashboard`
   - File path: `app.py`
   - Click "Deploy"

5. **Share your link:**
   ```
   https://stock-advisor-dashboard-YOUR_USERNAME.streamlit.app
   ```

## 🔧 Configuration Files

### `.streamlit/config.toml` (Already created)
```toml
[server]
headless = true
enableCORS = false
port = 8501

[browser]
gatherUsageStats = false

[theme]
primaryColor = "#1f77b4"
backgroundColor = "#ffffff"
secondaryBackgroundColor = "#f0f2f6"
textColor = "#262730"
```

### `requirements.txt` (Already created)
```
streamlit>=1.28.0
pandas>=2.0.0
numpy>=1.24.0
requests>=2.31.0
yfinance>=0.2.18
plotly>=5.17.0
```

## 🎯 Recommended: Streamlit Cloud

**Why Streamlit Cloud is best:**
- ✅ Free hosting
- ✅ Automatic deployments from GitHub
- ✅ No server management
- ✅ Built for Streamlit apps
- ✅ Easy sharing and collaboration

## 📱 Sharing Your App

Once deployed, you can share your app via:

1. **Direct Link**: `https://your-app-name.streamlit.app`
2. **QR Code**: Generate QR code for mobile access
3. **Embed**: Embed in websites or documentation
4. **Social Media**: Share on LinkedIn, Twitter, etc.

## 🔍 Testing Your Deployment

After deployment, test these features:

1. **Input Methods:**
   - Enter stock symbols: `RELIANCE.NS, TCS.NS, HDFCBANK.NS`
   - Add screener URLs
   - Adjust capital range

2. **Output Features:**
   - Check all 5 tabs work
   - Verify charts load
   - Test refresh functionality
   - Confirm alerts display

3. **Sample Data:**
   - Use the sample stock symbols provided
   - Check risk profiles and recommendations
   - Verify emoji indicators

## 🚨 Troubleshooting

### Common Issues:

1. **Import Errors:**
   - Ensure `requirements.txt` is in root directory
   - Check all dependencies are listed

2. **Data Fetching Issues:**
   - Yahoo Finance API might have rate limits
   - Some stocks might not have data

3. **Deployment Failures:**
   - Check file paths are correct
   - Ensure `app.py` is in root directory
   - Verify all files are committed to GitHub

### Support:
- Streamlit Cloud: [docs.streamlit.io](https://docs.streamlit.io)
- GitHub Issues: Create issue in your repository
- Community: [discuss.streamlit.io](https://discuss.streamlit.io)

## 🎉 Success!

Once deployed, your **"Shubh's Stock Agent"** dashboard will be live and shareable with anyone in the world!

**Happy Deploying! 🚀** 