#!/usr/bin/env python3
"""
Launcher script for DNA Verification Streamlit App
"""

import subprocess
import sys
import os
from pathlib import Path

def check_dependencies():
    """Check if required packages are installed."""
    required_packages = ['streamlit', 'plotly', 'numpy']
    missing_packages = []
    
    for package in required_packages:
        try:
            __import__(package)
        except ImportError:
            missing_packages.append(package)
    
    if missing_packages:
        print(f"Missing packages: {', '.join(missing_packages)}")
        print("Installing dependencies...")
        subprocess.check_call([sys.executable, '-m', 'pip', 'install', '-r', 'requirements.txt'])
        print("Dependencies installed successfully!")

def main():
    """Launch the Streamlit DNA verification app."""
    print("🧬 DNA Verification - Octopouce Project")
    print("=" * 40)
    
    # Check dependencies
    try:
        check_dependencies()
    except Exception as e:
        print(f"Error installing dependencies: {e}")
        print("Please install manually: pip install -r requirements.txt")
        return
    
    # Get the directory of this script
    script_dir = Path(__file__).parent
    app_file = script_dir / "dna_app.py"
    
    if not app_file.exists():
        print(f"Error: {app_file} not found!")
        return
    
    print("\n🚀 Starting DNA Verification Application...")
    print("📱 The app will open in your default web browser.")
    print("🔗 URL: http://localhost:8501")
    print("\n⚠️  To stop the application, press Ctrl+C in this terminal.\n")
    
    try:
        # Launch Streamlit app
        subprocess.run([
            sys.executable, '-m', 'streamlit', 'run', 
            str(app_file),
            '--server.port=8501',
            '--server.headless=false',
            '--browser.gatherUsageStats=false'
        ])
    except KeyboardInterrupt:
        print("\n🛑 Application stopped by user.")
    except Exception as e:
        print(f"\n❌ Error running application: {e}")

if __name__ == "__main__":
    main()