#!/usr/bin/env python3
"""
Launcher script for the NGO Impact Dashboard.
Run this script to start the dashboard application.
"""

import subprocess
import sys
import os

def main():
    """Launch the NGO Impact Dashboard."""
    print("🌍 Starting NGO Impact Measurement Dashboard...")
    print("📊 Loading application...")
    
    try:
        # Change to the project directory
        os.chdir(os.path.dirname(os.path.abspath(__file__)))
        
        # Run the Streamlit app
        cmd = [
            "uv", "run", "streamlit", "run", "main.py",
            "--server.headless", "false",
            "--server.port", "8501",
            "--browser.gatherUsageStats", "false"
        ]
        
        print("🚀 Dashboard will open in your browser at: http://localhost:8501")
        print("💡 Use Ctrl+C to stop the application")
        print("-" * 50)
        
        subprocess.run(cmd)
        
    except KeyboardInterrupt:
        print("\n👋 Dashboard stopped. Thank you for using NGO Impact Dashboard!")
    except Exception as e:
        print(f"❌ Error starting dashboard: {e}")
        print("💡 Make sure you have uv installed and dependencies are set up")
        sys.exit(1)

if __name__ == "__main__":
    main()