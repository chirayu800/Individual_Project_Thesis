"""
Grocery Mart Sales Optimization System
=======================================
Main entry point for the system.

Run this file to start the Streamlit dashboard:
    streamlit run main.py

Or use the dashboard directly:
    streamlit run frontend/dashboard.py
"""

import subprocess
import sys
from pathlib import Path

if __name__ == "__main__":
    # Check if streamlit is installed
    try:
        import streamlit
    except ImportError:
        print("Streamlit is not installed. Installing requirements...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
    
    # Run the dashboard
    dashboard_path = Path(__file__).parent / "frontend" / "dashboard.py"
    subprocess.run([sys.executable, "-m", "streamlit", "run", str(dashboard_path)])

