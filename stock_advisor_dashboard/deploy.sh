#!/bin/bash

# Deployment script for Shubh's Stock Agent Dashboard

echo "🚀 Deploying Shubh's Stock Agent Dashboard to Streamlit Cloud..."
echo "================================================================"

# Check if git is installed
if ! command -v git &> /dev/null; then
    echo "❌ Git is not installed. Please install Git first."
    exit 1
fi

echo "✅ Git found: $(git --version)"

# Check if we're in the right directory
if [ ! -f "app.py" ]; then
    echo "❌ app.py not found. Please run this script from the stock_advisor_dashboard directory."
    exit 1
fi

echo "✅ Found app.py"

# Initialize git repository if not already done
if [ ! -d ".git" ]; then
    echo "📦 Initializing git repository..."
    git init
    echo "✅ Git repository initialized"
else
    echo "✅ Git repository already exists"
fi

# Add all files
echo "📁 Adding files to git..."
git add .

# Commit changes
echo "💾 Committing changes..."
git commit -m "Deploy Shubh's Stock Agent Dashboard"

echo ""
echo "🎯 Next Steps:"
echo "=============="
echo ""
echo "1. Create a GitHub repository:"
echo "   - Go to https://github.com/new"
echo "   - Name it: stock-advisor-dashboard"
echo "   - Make it PUBLIC"
echo "   - Don't initialize with README"
echo ""
echo "2. Connect your local repository:"
echo "   git remote add origin https://github.com/YOUR_USERNAME/stock-advisor-dashboard.git"
echo "   git branch -M main"
echo "   git push -u origin main"
echo ""
echo "3. Deploy to Streamlit Cloud:"
echo "   - Go to https://share.streamlit.io"
echo "   - Sign in with GitHub"
echo "   - Click 'New app'"
echo "   - Repository: YOUR_USERNAME/stock-advisor-dashboard"
echo "   - File path: app.py"
echo "   - Click 'Deploy'"
echo ""
echo "4. Your app will be live at:"
echo "   https://stock-advisor-dashboard-YOUR_USERNAME.streamlit.app"
echo ""
echo "📋 Quick commands (replace YOUR_USERNAME with your GitHub username):"
echo "git remote add origin https://github.com/YOUR_USERNAME/stock-advisor-dashboard.git"
echo "git branch -M main"
echo "git push -u origin main"
echo ""
echo "🎉 After deployment, you can share your link with anyone!" 