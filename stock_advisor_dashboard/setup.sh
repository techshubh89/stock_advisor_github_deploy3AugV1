#!/bin/bash

# Setup script for Shubh's Stock Agent Dashboard

echo "🚀 Setting up Shubh's Stock Agent Dashboard..."
echo "================================================"

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3.8 or higher."
    exit 1
fi

echo "✅ Python 3 found: $(python3 --version)"

# Check if pip is installed
if ! command -v pip3 &> /dev/null; then
    echo "❌ pip3 is not installed. Please install pip."
    exit 1
fi

echo "✅ pip3 found"

# Create virtual environment (optional)
read -p "🤔 Do you want to create a virtual environment? (y/n): " create_venv
if [[ $create_venv == "y" || $create_venv == "Y" ]]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv venv
    source venv/bin/activate
    echo "✅ Virtual environment created and activated"
fi

# Install dependencies
echo "📦 Installing dependencies..."
pip3 install -r requirements.txt

if [ $? -eq 0 ]; then
    echo "✅ Dependencies installed successfully"
else
    echo "❌ Failed to install dependencies"
    exit 1
fi

# Test imports
echo "🧪 Testing imports..."
python3 -c "
import streamlit
import pandas
import yfinance
import plotly
print('✅ All dependencies imported successfully')
"

if [ $? -eq 0 ]; then
    echo "✅ All tests passed"
else
    echo "❌ Import test failed"
    exit 1
fi

echo ""
echo "🎉 Setup completed successfully!"
echo ""
echo "📋 To run the dashboard:"
echo "   python3 run.py"
echo "   OR"
echo "   streamlit run app.py"
echo ""
echo "🌐 The dashboard will be available at: http://localhost:8501"
echo ""
echo "📚 For more information, see README.md" 