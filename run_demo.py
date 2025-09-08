#!/usr/bin/env python3
"""
Demo launcher for the NGO Impact Dashboard with sample data.
Run this script to see the dashboard with pre-loaded sample data.
"""

import subprocess
import sys
import os

def main():
    """Launch the NGO Impact Dashboard demo."""
    print("🌍 Starting NGO Impact Dashboard - DEMO MODE")
    print("🌱 Loading with sample data from Green Future Foundation...")
    
    try:
        # Change to the project directory
        os.chdir(os.path.dirname(os.path.abspath(__file__)))
        
        # Run the demo Streamlit app
        cmd = [
            "uv", "run", "streamlit", "run", "demo.py",
            "--server.headless", "false",
            "--server.port", "8501",
            "--browser.gatherUsageStats", "false"
        ]
        
        print("🚀 Demo dashboard will open in your browser at: http://localhost:8501")
        print("📊 Sample data includes 6 months of environmental NGO impact data")
        print("💡 Use Ctrl+C to stop the application")
        print("-" * 50)
        
        subprocess.run(cmd)
        
    except KeyboardInterrupt:
        print("\n👋 Demo stopped. Thank you for trying NGO Impact Dashboard!")
    except Exception as e:
        print(f"❌ Error starting demo: {e}")
        print("💡 Make sure you have uv installed and dependencies are set up")
        sys.exit(1)

if __name__ == "__main__":
    main()