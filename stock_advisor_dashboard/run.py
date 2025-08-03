#!/usr/bin/env python3
"""
Launcher script for Shubh's Stock Agent Dashboard
"""

import subprocess
import sys
import os

def main():
    """Launch the Streamlit application"""
    print("🚀 Starting Shubh's Stock Agent Dashboard...")
    print("📈 Loading stock advisor application...")
    
    # Check if requirements are installed
    try:
        import streamlit
        import pandas
        import yfinance
        import plotly
        print("✅ All dependencies are installed")
    except ImportError as e:
        print(f"❌ Missing dependency: {e}")
        print("Please run: pip install -r requirements.txt")
        return
    
    # Launch the Streamlit app
    try:
        print("🌐 Opening dashboard in your browser...")
        print("📍 Dashboard will be available at: http://localhost:8501")
        print("🔄 Press Ctrl+C to stop the application")
        print("-" * 50)
        
        # Run streamlit
        subprocess.run([sys.executable, "-m", "streamlit", "run", "app.py", "--server.port", "8501"])
        
    except KeyboardInterrupt:
        print("\n👋 Dashboard stopped. Goodbye!")
    except Exception as e:
        print(f"❌ Error launching dashboard: {e}")

if __name__ == "__main__":
    main() 