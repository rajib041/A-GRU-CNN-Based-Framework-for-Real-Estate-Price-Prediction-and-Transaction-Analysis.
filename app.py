#!/usr/bin/env python3
"""
Flask Web Application for Real Estate Price Predictor
====================================================

This Flask app serves the web UI and provides API endpoints to connect
with the GRU-CNN model for real estate price prediction.
"""

from flask import Flask, render_template, request, jsonify, send_from_directory
from flask_cors import CORS
import pandas as pd
import numpy as np
import json
import os
import sys
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')

# Add current directory to path to import our modules
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Import our custom modules
from data_preprocessing import RealEstateDataPreprocessor
from gru_cnn_model import GRUCNNModel
from transaction_analysis import RealEstateTransactionAnalyzer
from model_evaluation import ModelEvaluator
from config import get_config

app = Flask(__name__)
CORS(app)  # Enable CORS for all routes

# Global variables for model and preprocessor
model = None
preprocessor = None
analyzer = None
config = get_config()

def initialize_model():
    """Initialize the GRU-CNN model and preprocessor"""
    global model, preprocessor, analyzer
    
    try:
        print("Initializing GRU-CNN model...")
        
        # Initialize preprocessor
        preprocessor = RealEstateDataPreprocessor()
        
        # Initialize analyzer
        analyzer = RealEstateTransactionAnalyzer()
        
        # Initialize model
        model = GRUCNNModel()
        
        # Generate sample data and train a simple model for demo
        print("Generating sample data and training model...")
        sample_data = preprocessor.generate_sample_data(n_samples=1000)
        
        # Prepare data
        X_train, X_test, y_train, y_test, scaler = preprocessor.prepare_data(sample_data)
        
        # Build and train model
        model.build_simple_model(X_train.shape[1:])
        model.train(X_train, y_train, X_test, y_test, epochs=50, verbose=0)
        
        print("Model initialized successfully!")
        return True
        
    except Exception as e:
        print(f"Error initializing model: {e}")
        return False

@app.route('/')
def index():
    """Serve the main HTML page"""
    return send_from_directory('.', 'index.html')

@app.route('/static/<path:filename>')
def static_files(filename):
    """Serve static files (CSS, JS)"""
    return send_from_directory('static', filename)

@app.route('/api/predict', methods=['POST'])
def predict():
    """API endpoint for price prediction"""
    try:
        # Get input data from request
        data = request.get_json()
        
        if not data:
            return jsonify({'error': 'No data provided'}), 400
        
        # Validate required fields
        required_fields = ['city', 'location', 'propertyType', 'size', 'bedrooms', 'bathrooms', 'age', 'condition']
        for field in required_fields:
            if field not in data:
                return jsonify({'error': f'Missing required field: {field}'}), 400
        
        # Create DataFrame from input data
        input_df = pd.DataFrame([{
            'city': data['city'],
            'location': data['location'],
            'property_type': data['propertyType'],
            'size_sqft': float(data['size']),
            'bedrooms': int(data['bedrooms']),
            'bathrooms': float(data['bathrooms']),
            'age_years': int(data['age']),
            'condition': data['condition']
        }])
        
        # Make prediction
        if model is not None:
            # Prepare data for model
            X_pred = preprocessor.prepare_single_prediction(input_df)
            
            # Make prediction
            predicted_price = model.predict(X_pred)[0][0]
            
            # Calculate confidence (simplified)
            confidence = calculate_confidence(input_df, predicted_price)
            
        else:
            # Fallback to simulation if model not available
            predicted_price = simulate_prediction(input_df)
            confidence = 75 + np.random.randint(0, 20)
        
        # Generate property summary and market analysis
        property_summary = generate_property_summary(input_df.iloc[0])
        market_analysis = generate_market_analysis(input_df.iloc[0], predicted_price)
        
        # Prepare response
        response = {
            'predicted_price': int(predicted_price),
            'confidence': int(confidence),
            'property_summary': property_summary,
            'market_analysis': market_analysis,
            'timestamp': datetime.now().isoformat()
        }
        
        return jsonify(response)
        
    except Exception as e:
        print(f"Prediction error: {e}")
        return jsonify({'error': 'Prediction failed'}), 500

@app.route('/api/analyze', methods=['POST'])
def analyze():
    """API endpoint for transaction analysis"""
    try:
        data = request.get_json()
        
        if not data or 'transactions' not in data:
            return jsonify({'error': 'No transaction data provided'}), 400
        
        # Convert to DataFrame
        df = pd.DataFrame(data['transactions'])
        
        # Perform analysis
        if analyzer is not None:
            analysis_results = {
                'basic_stats': analyzer.basic_statistics(df),
                'location_analysis': analyzer.location_analysis(df),
                'property_type_analysis': analyzer.property_type_analysis(df),
                'market_trends': analyzer.market_trends_summary(df)
            }
        else:
            # Fallback analysis
            analysis_results = perform_basic_analysis(df)
        
        return jsonify(analysis_results)
        
    except Exception as e:
        print(f"Analysis error: {e}")
        return jsonify({'error': 'Analysis failed'}), 500

@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'model_loaded': model is not None,
        'timestamp': datetime.now().isoformat()
    })

def calculate_confidence(input_data, predicted_price):
    """Calculate prediction confidence based on input data quality"""
    confidence = 70  # Base confidence
    
    # Factors that increase confidence
    if input_data['size'].iloc[0] > 1000:
        confidence += 10
    if input_data['bedrooms'].iloc[0] >= 2:
        confidence += 5
    if input_data['condition'].iloc[0] in ['Excellent', 'Good']:
        confidence += 5
    if input_data['age'].iloc[0] < 20:
        confidence += 5
    
    # Add some randomness
    confidence += np.random.randint(-5, 10)
    
    return min(95, max(60, confidence))

def simulate_prediction(input_data):
    """Simulate prediction for Indian real estate"""
    # Indian city base prices per sq ft (in INR)
    city_base_prices = {
        'Mumbai': 25000, 'Delhi': 18000, 'Bangalore': 12000,
        'Hyderabad': 8000, 'Chennai': 10000, 'Pune': 9000,
        'Kolkata': 7000, 'Ahmedabad': 6000, 'Jaipur': 5000, 'Lucknow': 4000
    }
    
    # Property type multipliers
    type_multipliers = {
        'Apartment': 1.0, 'Villa': 1.3, 'Independent House': 1.2,
        'Penthouse': 1.5, 'Studio': 0.8, 'Duplex': 1.1
    }
    
    # Condition multipliers
    condition_multipliers = {
        'Excellent': 1.2, 'Good': 1.1, 'Average': 1.0,
        'Fair': 0.9, 'Poor': 0.7
    }
    
    # Get base price per sq ft for the city
    city = input_data['city'].iloc[0]
    base_price_per_sqft = city_base_prices.get(city, 10000)
    
    # Calculate price per sq ft
    price_per_sqft = base_price_per_sqft
    price_per_sqft *= type_multipliers.get(input_data['property_type'].iloc[0], 1.0)
    price_per_sqft *= condition_multipliers.get(input_data['condition'].iloc[0], 1.0)
    
    # Age factor
    age = input_data['age_years'].iloc[0]
    if age == 0:
        price_per_sqft *= 1.1  # New property premium
    elif age > 20:
        price_per_sqft *= 0.7  # Old property discount
    elif age > 10:
        price_per_sqft *= 0.85  # Moderate age discount
    
    # Bedroom factor
    bedrooms = input_data['bedrooms'].iloc[0]
    if bedrooms >= 3:
        price_per_sqft *= 1.05  # Premium for 3+ bedrooms
    
    # Calculate total price
    size = input_data['size_sqft'].iloc[0]
    total_price = price_per_sqft * size
    
    # Add randomness
    total_price *= (0.9 + np.random.random() * 0.2)
    
    return total_price

def generate_property_summary(property_data):
    """Generate HTML summary of property details"""
    return f"""
        <p><strong>City:</strong> {property_data['city']}</p>
        <p><strong>Location:</strong> {property_data['location']}</p>
        <p><strong>Property Type:</strong> {property_data['property_type']}</p>
        <p><strong>Size:</strong> {property_data['size_sqft']} sq ft</p>
        <p><strong>Bedrooms:</strong> {property_data['bedrooms']}</p>
        <p><strong>Bathrooms:</strong> {property_data['bathrooms']}</p>
        <p><strong>Age:</strong> {property_data['age_years']} years</p>
        <p><strong>Condition:</strong> {property_data['condition']}</p>
    """

def generate_market_analysis(property_data, predicted_price):
    """Generate market analysis HTML for Indian real estate"""
    city = property_data['city']
    
    # Average prices by city (in INR)
    city_avg_prices = {
        'Mumbai': 30000000, 'Delhi': 25000000, 'Bangalore': 18000000,
        'Hyderabad': 12000000, 'Chennai': 15000000, 'Pune': 14000000,
        'Kolkata': 10000000, 'Ahmedabad': 8000000, 'Jaipur': 7000000, 'Lucknow': 5000000
    }
    
    avg_price = city_avg_prices.get(city, 15000000)
    price_diff = predicted_price - avg_price
    price_diff_percent = (price_diff / avg_price * 100) if avg_price > 0 else 0
    
    # Market status
    if price_diff > avg_price * 0.1:
        market_status = 'Above Market'
        status_color = '#48bb78'
    elif price_diff < -avg_price * 0.1:
        market_status = 'Below Market'
        status_color = '#f56565'
    else:
        market_status = 'Average'
        status_color = '#667eea'
    
    # Market trends for Indian cities
    trends = {
        'Mumbai': 'Rising rapidly due to high demand and limited supply',
        'Delhi': 'Stable with steady appreciation',
        'Bangalore': 'Rising due to IT sector growth',
        'Hyderabad': 'Rising with good infrastructure development',
        'Chennai': 'Stable with moderate growth',
        'Pune': 'Rising due to industrial development',
        'Kolkata': 'Stable market conditions',
        'Ahmedabad': 'Stable with good investment potential',
        'Jaipur': 'Rising due to tourism and development',
        'Lucknow': 'Stable with moderate appreciation'
    }
    
    trend = trends.get(city, 'Stable market conditions')
    
    return f"""
        <p><strong>Market Status:</strong> <span style="color: {status_color}">{market_status}</span></p>
        <p><strong>Average Price in {city}:</strong> ₹{avg_price:,}</p>
        <p><strong>Price Difference:</strong> {'+' if price_diff > 0 else ''}₹{abs(price_diff):,} ({price_diff_percent:.1f}%)</p>
        <p><strong>Market Trend:</strong> {trend}</p>
    """

def perform_basic_analysis(df):
    """Perform basic analysis when analyzer is not available"""
    try:
        basic_stats = {
            'total_properties': len(df),
            'avg_price': df['price'].mean() if 'price' in df.columns else 0,
            'median_price': df['price'].median() if 'price' in df.columns else 0,
            'price_range': {
                'min': df['price'].min() if 'price' in df.columns else 0,
                'max': df['price'].max() if 'price' in df.columns else 0
            }
        }
        
        return {
            'basic_stats': basic_stats,
            'message': 'Basic analysis completed'
        }
    except Exception as e:
        return {
            'error': f'Analysis failed: {str(e)}',
            'basic_stats': {}
        }

if __name__ == '__main__':
    # Initialize model
    model_initialized = initialize_model()
    
    if model_initialized:
        print("✅ Model initialized successfully!")
    else:
        print("⚠️  Model initialization failed. Using simulation mode.")
    
    # Run Flask app
    print("🚀 Starting Flask web server...")
    print("📱 Web UI available at: http://localhost:5000")
    print("🔌 API endpoints:")
    print("   - POST /api/predict - Price prediction")
    print("   - POST /api/analyze - Transaction analysis")
    print("   - GET  /api/health - Health check")
    
    app.run(debug=True, host='0.0.0.0', port=5000) 