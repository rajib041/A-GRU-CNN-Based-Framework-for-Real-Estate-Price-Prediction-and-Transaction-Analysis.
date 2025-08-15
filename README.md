# GRU-CNN Real Estate Price Prediction & Transaction Analysis Framework

A comprehensive Python framework for real estate price prediction and market analysis using a hybrid GRU-CNN architecture with TensorFlow/Keras. Features both a command-line interface and a modern web application with Indian real estate dataset support.

## 🌟 Overview

This framework provides a complete solution for real estate price prediction and market analysis, combining the power of Convolutional Neural Networks (CNN) for feature extraction and Gated Recurrent Units (GRU) for temporal modeling. The framework includes:

- **Command-line interface** for batch processing and analysis
- **Modern web application** with responsive UI
- **Indian real estate dataset** with realistic market data
- **Comprehensive transaction analysis** and market insights
- **Advanced model evaluation** with multiple metrics

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Installation

1. **Clone or download the project**:
   ```bash
   git clone <repository-url>
   cd real-estate-prediction-framework
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

## 🎯 How to Run

### Option 1: Web Application (Recommended)

**Start the web application with automated setup:**
```bash
python run_web_app.py
```

**Or start manually:**
```bash
python app.py
```

**Access the web interface:**
- Open your browser and go to: `http://localhost:5000`
- Fill in property details and get instant predictions
- View market analysis and trends

### Option 2: Command Line Interface

**Run the complete framework:**
```bash
python main.py
```

**Run specific components:**
```bash
# Data preprocessing and model training
python example_usage.py

# Test the web application
python test_web_app.py
```

### Option 3: Indian Real Estate Dataset

**Generate and analyze Indian real estate data:**
```bash
python indian_real_estate_dataset.py
```

## 📁 Project Structure

```
real-estate-prediction-framework/
├── 📄 Core Files
│   ├── app.py                          # Flask web application
│   ├── main.py                         # Main CLI execution script
│   ├── config.py                       # Configuration settings
│   └── requirements.txt                # Python dependencies
│
├── 🧠 AI/ML Components
│   ├── data_preprocessing.py           # Data preprocessing module
│   ├── gru_cnn_model.py               # GRU-CNN model implementation
│   ├── transaction_analysis.py         # Market analysis module
│   ├── model_evaluation.py            # Model evaluation metrics
│   └── indian_real_estate_dataset.py   # Indian dataset generator
│
├── 🌐 Web Application
│   ├── run_web_app.py                  # Web app startup script
│   ├── test_web_app.py                 # Web app testing
│   ├── index.html                      # Main web interface
│   └── static/
│       ├── css/style.css               # Modern responsive styling
│       └── js/app.js                   # Interactive JavaScript
│
├── 📊 Data & Examples
│   ├── indian_real_estate_data.csv     # Sample Indian real estate data
│   └── example_usage.py                # Usage examples
│
└── 📚 Documentation
    ├── README.md                       # This file
    ├── WEB_README.md                   # Web application guide
    ├── INDIAN_REAL_ESTATE_README.md    # Indian dataset guide
    ├── WEB_APPLICATION_SUMMARY.md      # Web app summary
    └── INDIAN_APPLICATION_SUMMARY.md   # Indian app summary
```

## 🌟 Features

### Core Components
- **GRU-CNN Hybrid Model**: Combines CNN layers for spatial feature extraction with GRU layers for temporal modeling
- **Data Preprocessing**: Automatic handling of numerical and categorical features with normalization and encoding
- **Transaction Analysis**: Comprehensive market analysis with location-based and property-type insights
- **Model Evaluation**: Complete evaluation suite with MAE, RMSE, R², and custom metrics
- **Interactive Visualizations**: Matplotlib and Plotly-based dashboards for data exploration

### Web Application Features
- **Modern, Responsive Design**: Beautiful UI that works on desktop, tablet, and mobile devices
- **Real-time Predictions**: Instant price predictions using the GRU-CNN model
- **Interactive Forms**: User-friendly input forms with validation
- **Visual Results**: Clear presentation of predictions with confidence scores
- **Market Analysis**: Detailed market insights and trends
- **Save & Share**: Save predictions locally and share results

### Indian Real Estate Dataset
- **10 Major Indian Cities**: Mumbai, Delhi, Bangalore, Hyderabad, Chennai, Pune, Kolkata, Ahmedabad, Jaipur, Lucknow
- **INR Pricing**: All predictions and analysis in Indian Rupees (₹)
- **Indian Property Types**: Apartment, Villa, Independent House, Penthouse, Studio, Duplex
- **Realistic Market Data**: Based on actual Indian real estate market conditions

## 🔧 Framework Components

### 1. Data Preprocessing (`data_preprocessing.py`)

The `RealEstateDataPreprocessor` class handles:
- **Feature identification**: Automatic detection of numerical and categorical features
- **Missing value handling**: Median imputation for numerical, mode for categorical
- **Feature encoding**: Label encoding and one-hot encoding options
- **Normalization**: StandardScaler for numerical features
- **Sequence creation**: Prepares data for GRU model training

```python
from data_preprocessing import RealEstateDataPreprocessor

preprocessor = RealEstateDataPreprocessor()
data_dict = preprocessor.prepare_data(df, target_col='price')
```

### 2. GRU-CNN Model (`gru_cnn_model.py`)

The `GRUCNNModel` class implements:
- **Hybrid architecture**: CNN layers for feature extraction + GRU layers for temporal modeling
- **Flexible architecture**: Configurable CNN filters, GRU units, and dense layers
- **Training utilities**: Early stopping, learning rate reduction, model checkpointing
- **Evaluation methods**: Comprehensive prediction and evaluation functions

```python
from gru_cnn_model import GRUCNNModel

model = GRUCNNModel(input_shape=(sequence_length, n_features))
model.build_simple_model(input_shape)
history = model.train(X_train, y_train, X_val, y_val)
```

### 3. Transaction Analysis (`transaction_analysis.py`)

The `RealEstateTransactionAnalyzer` class provides:
- **Market statistics**: Basic price and transaction statistics
- **Location analysis**: Price trends and transaction volume by location
- **Property type analysis**: Insights by property type
- **Size analysis**: Property size distribution and trends
- **Interactive visualizations**: Matplotlib and Plotly dashboards

```python
from transaction_analysis import RealEstateTransactionAnalyzer

analyzer = RealEstateTransactionAnalyzer(df)
location_stats = analyzer.location_analysis()
analyzer.plot_price_distribution()
```

### 4. Model Evaluation (`model_evaluation.py`)

The `ModelEvaluator` class includes:
- **Comprehensive metrics**: MAE, RMSE, R², MAPE, and custom metrics
- **Residual analysis**: Statistical analysis of prediction errors
- **Visualization tools**: Multiple evaluation plots and charts
- **Model comparison**: Compare multiple models side-by-side
- **Report generation**: Automated evaluation reports

```python
from model_evaluation import ModelEvaluator

evaluator = ModelEvaluator(y_true, y_pred)
evaluator.print_metrics()
evaluator.plot_evaluation_metrics()
```

## 🌐 Web Application Usage

### Starting the Web App

1. **Automated Setup (Recommended)**:
   ```bash
   python run_web_app.py
   ```

2. **Manual Setup**:
   ```bash
   pip install -r requirements.txt
   python app.py
   ```

3. **Access the Interface**:
   - Open browser: `http://localhost:5000`
   - Fill in property details
   - Get instant price predictions

### Web Interface Features

1. **Property Input Form**:
   - Location (Downtown, Suburban, Rural, Coastal, Mountain)
   - Property Type (House, Apartment, Condo, Townhouse, Villa)
   - Size (square footage)
   - Bedrooms and Bathrooms
   - Age (years)
   - Condition (Excellent, Good, Fair, Poor)

2. **Results Display**:
   - Estimated property value
   - Confidence score
   - Market analysis
   - Price comparison with similar properties

3. **Additional Features**:
   - Save predictions locally
   - Share results
   - Market trends visualization
   - Historical data analysis

## 🔌 API Endpoints

The web application provides REST API endpoints:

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
  "confidence": 0.85,
  "market_status": "Above Average",
  "analysis": "Property is priced above market average..."
}
```

### POST `/api/analyze`
Get market analysis for a specific area.

### GET `/api/health`
Health check endpoint.

## 📊 Usage Examples

### Basic CLI Usage

```python
# Run the complete framework
python main.py
```

### Custom Implementation

```python
import pandas as pd
from data_preprocessing import RealEstateDataPreprocessor
from gru_cnn_model import GRUCNNModel
from transaction_analysis import RealEstateTransactionAnalyzer
from model_evaluation import ModelEvaluator

# 1. Load and preprocess data
preprocessor = RealEstateDataPreprocessor()
df = preprocessor.generate_sample_data(n_samples=1000)
data_dict = preprocessor.prepare_data(df, target_col='price')

# 2. Train GRU-CNN model
model = GRUCNNModel(input_shape=(10, len(data_dict['feature_names'])))
model.build_simple_model(input_shape)
history = model.train(
    data_dict['X_train_seq'], data_dict['y_train_seq'],
    data_dict['X_val_seq'], data_dict['y_val_seq']
)

# 3. Analyze market trends
analyzer = RealEstateTransactionAnalyzer(df)
market_summary = analyzer.market_trends_summary()

# 4. Evaluate model performance
predictions = model.predict(data_dict['X_test_seq'])
evaluator = ModelEvaluator(data_dict['y_test_seq'], predictions.flatten())
evaluator.print_metrics()
```

### Indian Real Estate Dataset Usage

```python
from indian_real_estate_dataset import IndianRealEstateDataset

# Generate Indian real estate data
dataset_generator = IndianRealEstateDataset()
indian_data = dataset_generator.generate_indian_dataset(n_samples=5000)

# Analyze Indian market
analyzer = RealEstateTransactionAnalyzer(indian_data)
mumbai_stats = analyzer.location_analysis('Mumbai')
```

## 🏗️ Model Architecture

The GRU-CNN hybrid model combines:

1. **CNN Layers**: Extract spatial features from input sequences
   - Conv1D layers with ReLU activation
   - Batch normalization and dropout for regularization
   - MaxPooling for dimension reduction

2. **GRU Layers**: Capture temporal dependencies
   - Multiple GRU layers with decreasing units
   - Dropout and recurrent dropout for regularization
   - Batch normalization between layers

3. **Dense Layers**: Final prediction layers
   - Multiple dense layers with ReLU activation
   - Dropout for regularization
   - Linear output layer for price prediction

## 📈 Evaluation Metrics

The framework provides comprehensive evaluation metrics:

- **MAE (Mean Absolute Error)**: Average absolute prediction error
- **RMSE (Root Mean Squared Error)**: Square root of average squared error
- **R² Score**: Coefficient of determination (0-1, higher is better)
- **MAPE (Mean Absolute Percentage Error)**: Average percentage error
- **Prediction Accuracy**: Percentage of predictions within 5%, 10%, 20% thresholds
- **Residual Analysis**: Statistical analysis of prediction errors

## 🎨 Visualization Features

### Transaction Analysis Plots
- Price distribution histograms and box plots
- Location-based analysis with bar charts
- Property type comparison visualizations
- Size vs. price scatter plots

### Model Evaluation Plots
- Predictions vs. actual values scatter plots
- Residual analysis plots
- Error distribution histograms
- Model comparison bar charts

### Interactive Dashboards
- Plotly-based interactive visualizations
- Real-time data exploration
- Customizable chart layouts

## 📦 Dependencies

### Core Dependencies
- **TensorFlow/Keras**: Deep learning framework
- **Pandas**: Data manipulation and analysis
- **NumPy**: Numerical computing
- **Scikit-learn**: Machine learning utilities
- **Matplotlib/Seaborn**: Static visualizations
- **Plotly**: Interactive visualizations

### Web Application Dependencies
- **Flask**: Web framework
- **Flask-CORS**: Cross-origin resource sharing
- **Jupyter**: Interactive development (optional)

### Additional ML Libraries
- **XGBoost**: Gradient boosting (optional)
- **LightGBM**: Light gradient boosting (optional)

## 🚀 Performance Tips

1. **Data Quality**: Ensure clean, consistent data for best results
2. **Feature Engineering**: Add domain-specific features for better predictions
3. **Hyperparameter Tuning**: Experiment with different model configurations
4. **Regularization**: Use dropout and batch normalization to prevent overfitting
5. **Early Stopping**: Monitor validation loss to prevent overfitting

## 🐛 Troubleshooting

### Common Issues

1. **Import Errors**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Port Already in Use**:
   ```bash
   # Change port in app.py or kill existing process
   python app.py --port 5001
   ```

3. **Model Training Issues**:
   - Check GPU availability for TensorFlow
   - Reduce batch size if memory issues occur
   - Use CPU-only TensorFlow if needed

4. **Web App Not Starting**:
   ```bash
   # Check if Flask is installed
   pip install flask flask-cors
   ```

## 🤝 Contributing

Contributions are welcome! Please feel free to submit pull requests or open issues for:
- Bug fixes
- New features
- Documentation improvements
- Performance optimizations

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- TensorFlow/Keras for the deep learning framework
- Scikit-learn for preprocessing and evaluation utilities
- Matplotlib and Plotly for visualization capabilities
- Pandas and NumPy for data manipulation
- Flask for the web framework

## 📞 Support

For questions, issues, or feature requests, please:
1. Check the existing issues
2. Create a new issue with detailed information
3. Provide sample data and error messages if applicable

---

**Happy Real Estate Analysis! 🏠📊** 