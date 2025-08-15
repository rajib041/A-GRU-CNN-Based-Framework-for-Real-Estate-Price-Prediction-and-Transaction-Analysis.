# Real Estate Price Predictor - Web Application

A modern, responsive web interface for the GRU-CNN-based real estate price prediction framework. This web application provides an intuitive user interface for property price predictions and market analysis.

## 🌟 Features

### Web Interface
- **Modern, Responsive Design**: Beautiful UI that works on desktop, tablet, and mobile devices
- **Real-time Predictions**: Instant price predictions using the GRU-CNN model
- **Interactive Forms**: User-friendly input forms with validation
- **Visual Results**: Clear presentation of predictions with confidence scores
- **Market Analysis**: Detailed market insights and trends
- **Save & Share**: Save predictions locally and share results

### Technical Features
- **Flask Backend**: Python web server with RESTful API endpoints
- **GRU-CNN Integration**: Direct connection to the deep learning model
- **Real-time Processing**: Fast predictions with loading animations
- **Error Handling**: Graceful fallback to simulation if model fails
- **CORS Support**: Cross-origin resource sharing enabled
- **Health Monitoring**: API health check endpoints

## 🚀 Quick Start

### Option 1: Automated Setup (Recommended)
```bash
# Run the automated startup script
python run_web_app.py
```

### Option 2: Manual Setup
```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Start the Flask application
python app.py
```

### Option 3: Direct Flask Run
```bash
# Install Flask dependencies
pip install flask flask-cors

# Run the application
python app.py
```

## 📱 Web Interface

Once started, open your browser and navigate to:
```
http://localhost:5000
```

### Using the Web Interface

1. **Fill Property Details**:
   - Location (Downtown, Suburban, Rural, Coastal, Mountain)
   - Property Type (House, Apartment, Condo, Townhouse, Villa)
   - Size (square footage)
   - Bedrooms and Bathrooms
   - Age (years)
   - Condition (Excellent, Good, Fair, Poor)

2. **Get Predictions**:
   - Click "Predict Price" to submit
   - View the estimated property value
   - See confidence score and market analysis
   - Save or share your results

3. **Additional Features**:
   - Reset form to start over
   - Save predictions to browser storage
   - Share results via social media or clipboard
   - Access help and about information

## 🔌 API Endpoints

The web application provides several REST API endpoints:

### POST `/api/predict`
Predict property price based on input features.

**Request Body:**
```json
{
  "location": "Downtown",
  "propertyType": "House",
  "size": 2000,
  "bedrooms": 3,
  "bathrooms": 2.5,
  "age": 15,
  "condition": "Good"
}
```

**Response:**
```json
{
  "predicted_price": 450000,
  "confidence": 85,
  "property_summary": "<HTML summary>",
  "market_analysis": "<HTML analysis>",
  "timestamp": "2024-01-01T12:00:00"
}
```

### POST `/api/analyze`
Analyze transaction data for market insights.

**Request Body:**
```json
{
  "transactions": [
    {
      "price": 450000,
      "location": "Downtown",
      "property_type": "House",
      "size": 2000,
      "bedrooms": 3,
      "bathrooms": 2.5,
      "age": 15,
      "condition": "Good"
    }
  ]
}
```

### GET `/api/health`
Check application health and model status.

**Response:**
```json
{
  "status": "healthy",
  "model_loaded": true,
  "timestamp": "2024-01-01T12:00:00"
}
```

## 🏗️ Architecture

### Frontend (HTML/CSS/JavaScript)
- **HTML**: Semantic structure with modern elements
- **CSS**: Responsive design with CSS Grid and Flexbox
- **JavaScript**: ES6+ with async/await for API calls
- **Features**: Form validation, animations, notifications

### Backend (Flask)
- **Flask**: Lightweight Python web framework
- **CORS**: Cross-origin resource sharing
- **API**: RESTful endpoints for predictions and analysis
- **Integration**: Direct connection to GRU-CNN model

### Model Integration
- **Data Preprocessing**: Real-time feature processing
- **GRU-CNN Model**: Deep learning predictions
- **Fallback**: Simulation mode if model unavailable
- **Confidence**: Dynamic confidence scoring

## 📁 File Structure

```
CNN-GRU/
├── index.html                 # Main web interface
├── app.py                     # Flask web application
├── run_web_app.py            # Automated startup script
├── static/
│   ├── css/
│   │   └── style.css         # Modern CSS styling
│   └── js/
│       └── app.js            # Frontend JavaScript
├── data_preprocessing.py      # Data preprocessing module
├── gru_cnn_model.py          # GRU-CNN model
├── transaction_analysis.py    # Market analysis
├── model_evaluation.py        # Model evaluation
├── config.py                  # Configuration
├── requirements.txt           # Python dependencies
└── WEB_README.md             # This file
```

## 🎨 UI Components

### Header
- Logo and application title
- Subtitle with model information

### Input Form
- Responsive grid layout
- Form validation with error states
- Input constraints and validation
- Submit and reset buttons

### Results Section
- Large prediction display
- Confidence indicator with progress bar
- Property summary card
- Market analysis card
- Action buttons (save/share)

### Loading Section
- Animated spinner
- Progress messages
- Smooth transitions

### Modal Dialogs
- About information
- Help documentation
- Contact details

## 🔧 Configuration

### Model Settings
Edit `config.py` to customize:
- Model parameters
- Training settings
- Feature engineering options
- Output configurations

### Web Settings
The Flask app can be configured in `app.py`:
- Host and port settings
- Debug mode
- CORS settings
- Model initialization

## 🚀 Deployment

### Local Development
```bash
python run_web_app.py
```

### Production Deployment
```bash
# Install production dependencies
pip install gunicorn

# Run with Gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

### Docker Deployment
```dockerfile
FROM python:3.9-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
EXPOSE 5000
CMD ["python", "app.py"]
```

## 🐛 Troubleshooting

### Common Issues

1. **Port Already in Use**
   ```bash
   # Change port in app.py
   app.run(debug=True, host='0.0.0.0', port=5001)
   ```

2. **Model Loading Failed**
   - Check TensorFlow installation
   - Verify model files exist
   - Check console for error messages

3. **API Connection Errors**
   - Ensure Flask server is running
   - Check browser console for CORS issues
   - Verify API endpoint URLs

4. **Dependencies Issues**
   ```bash
   # Reinstall dependencies
   pip install --upgrade -r requirements.txt
   ```

### Debug Mode
Enable debug mode for detailed error messages:
```python
app.run(debug=True, host='0.0.0.0', port=5000)
```

## 📊 Performance

### Optimization Tips
- Use production WSGI server (Gunicorn)
- Enable model caching
- Implement request rate limiting
- Use CDN for static files
- Enable compression

### Monitoring
- Health check endpoint: `/api/health`
- Console logging for debugging
- Error tracking and reporting

## 🔒 Security

### Best Practices
- Input validation on both frontend and backend
- CORS configuration for production
- Rate limiting for API endpoints
- Secure headers configuration
- Input sanitization

### Production Security
```python
# Add security headers
from flask_talisman import Talisman
Talisman(app, content_security_policy=None)
```

## 🤝 Contributing

### Development Setup
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

### Code Style
- Follow PEP 8 for Python code
- Use ESLint for JavaScript
- Maintain consistent formatting
- Add comments for complex logic

## 📄 License

This project is part of the GRU-CNN Real Estate Price Prediction Framework.

## 🆘 Support

For technical support:
- Check the troubleshooting section
- Review console error messages
- Test API endpoints directly
- Verify model initialization

---

**🎉 Enjoy using the Real Estate Price Predictor Web Application!** 