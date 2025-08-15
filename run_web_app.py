#!/usr/bin/env python3
"""
Startup Script for Real Estate Price Predictor Web Application
=============================================================

This script installs required dependencies and starts the Flask web application.
"""

import subprocess
import sys
import os
import time

def install_dependencies():
    """Install required Python packages"""
    print("📦 Installing dependencies...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ Dependencies installed successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Error installing dependencies: {e}")
        return False

def check_dependencies():
    """Check if required packages are installed"""
    required_packages = [
        'flask', 'tensorflow', 'pandas', 'numpy', 'scikit-learn',
        'matplotlib', 'seaborn', 'plotly'
    ]
    
    missing_packages = []
    for package in required_packages:
        try:
            __import__(package)
        except ImportError:
            missing_packages.append(package)
    
    if missing_packages:
        print(f"⚠️  Missing packages: {', '.join(missing_packages)}")
        return False
    else:
        print("✅ All required packages are installed!")
        return True

def start_web_app():
    """Start the Flask web application"""
    print("🚀 Starting Real Estate Price Predictor Web Application...")
    print("=" * 60)
    print("🌐 Web Interface: http://localhost:5000")
    print("🔌 API Endpoints:")
    print("   - POST /api/predict - Price prediction")
    print("   - POST /api/analyze - Transaction analysis")
    print("   - GET  /api/health - Health check")
    print("=" * 60)
    print("Press Ctrl+C to stop the server")
    print()
    
    try:
        # Import and run the Flask app
        from app import app
        app.run(debug=True, host='0.0.0.0', port=5000)
    except KeyboardInterrupt:
        print("\n🛑 Server stopped by user")
    except Exception as e:
        print(f"❌ Error starting server: {e}")

def main():
    """Main function"""
    print("🏠 Real Estate Price Predictor - Web Application")
    print("=" * 60)
    
    # Check if we're in the right directory
    if not os.path.exists('app.py'):
        print("❌ Error: app.py not found. Please run this script from the project root directory.")
        return
    
    # Check dependencies
    if not check_dependencies():
        print("📦 Installing missing dependencies...")
        if not install_dependencies():
            print("❌ Failed to install dependencies. Please install manually:")
            print("   pip install -r requirements.txt")
            return
    
    # Start the web application
    start_web_app()

if __name__ == "__main__":
    main() 