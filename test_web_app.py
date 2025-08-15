#!/usr/bin/env python3
"""
Test Script for Real Estate Price Predictor Web Application
==========================================================

This script tests the web application functionality and API endpoints.
"""

import requests
import json
import time
import sys

def test_health_endpoint():
    """Test the health check endpoint"""
    print("🔍 Testing health endpoint...")
    try:
        response = requests.get('http://localhost:5000/api/health')
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Health check passed: {data}")
            return True
        else:
            print(f"❌ Health check failed: {response.status_code}")
            return False
    except requests.exceptions.ConnectionError:
        print("❌ Could not connect to server. Is it running?")
        return False

def test_prediction_endpoint():
    """Test the prediction endpoint"""
    print("🔍 Testing prediction endpoint...")
    
    test_data = {
        "location": "Downtown",
        "propertyType": "House",
        "size": 2000,
        "bedrooms": 3,
        "bathrooms": 2.5,
        "age": 15,
        "condition": "Good"
    }
    
    try:
        response = requests.post(
            'http://localhost:5000/api/predict',
            json=test_data,
            headers={'Content-Type': 'application/json'}
        )
        
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Prediction successful:")
            print(f"   Predicted Price: ${data['predicted_price']:,}")
            print(f"   Confidence: {data['confidence']}%")
            print(f"   Timestamp: {data['timestamp']}")
            return True
        else:
            print(f"❌ Prediction failed: {response.status_code}")
            print(f"   Response: {response.text}")
            return False
    except requests.exceptions.ConnectionError:
        print("❌ Could not connect to server")
        return False

def test_web_interface():
    """Test if the web interface is accessible"""
    print("🔍 Testing web interface...")
    try:
        response = requests.get('http://localhost:5000/')
        if response.status_code == 200:
            print("✅ Web interface is accessible")
            return True
        else:
            print(f"❌ Web interface failed: {response.status_code}")
            return False
    except requests.exceptions.ConnectionError:
        print("❌ Could not access web interface")
        return False

def test_static_files():
    """Test if static files are served correctly"""
    print("🔍 Testing static files...")
    
    static_files = [
        '/static/css/style.css',
        '/static/js/app.js'
    ]
    
    for file_path in static_files:
        try:
            response = requests.get(f'http://localhost:5000{file_path}')
            if response.status_code == 200:
                print(f"✅ {file_path} is accessible")
            else:
                print(f"❌ {file_path} failed: {response.status_code}")
                return False
        except requests.exceptions.ConnectionError:
            print(f"❌ Could not access {file_path}")
            return False
    
    return True

def main():
    """Run all tests"""
    print("🧪 Testing Real Estate Price Predictor Web Application")
    print("=" * 60)
    
    # Wait a moment for server to start
    print("⏳ Waiting for server to start...")
    time.sleep(3)
    
    tests = [
        ("Health Endpoint", test_health_endpoint),
        ("Web Interface", test_web_interface),
        ("Static Files", test_static_files),
        ("Prediction Endpoint", test_prediction_endpoint)
    ]
    
    passed = 0
    total = len(tests)
    
    for test_name, test_func in tests:
        print(f"\n📋 Running {test_name} test...")
        if test_func():
            passed += 1
        else:
            print(f"❌ {test_name} test failed")
    
    print("\n" + "=" * 60)
    print(f"📊 Test Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! Web application is working correctly.")
        print("\n🌐 You can now access the web interface at:")
        print("   http://localhost:5000")
        print("\n📱 Features available:")
        print("   - Property price predictions")
        print("   - Market analysis")
        print("   - Interactive forms")
        print("   - Save and share results")
    else:
        print("⚠️  Some tests failed. Please check the server logs.")
        sys.exit(1)

if __name__ == "__main__":
    main() 