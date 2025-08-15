# GRU-CNN Real Estate Price Prediction & Transaction Analysis Framework

A comprehensive Python framework for real estate price prediction and market analysis using a hybrid GRU-CNN architecture with TensorFlow/Keras.

##  Overview

This framework provides a complete solution for real estate price prediction and market analysis, combining the power of Convolutional Neural Networks (CNN) for feature extraction and Gated Recurrent Units (GRU) for temporal modeling. The framework includes data preprocessing, model training, transaction analysis, and comprehensive evaluation metrics.

##  Features

### Core Components
- **GRU-CNN Hybrid Model**: Combines CNN layers for spatial feature extraction with GRU layers for temporal modeling
- **Data Preprocessing**: Automatic handling of numerical and categorical features with normalization and encoding
- **Transaction Analysis**: Comprehensive market analysis with location-based and property-type insights
- **Model Evaluation**: Complete evaluation suite with MAE, RMSE, R², and custom metrics
- **Interactive Visualizations**: Matplotlib and Plotly-based dashboards for data exploration

### Key Capabilities
- Real estate price prediction based on multiple features
- Automatic data preprocessing and feature engineering
- Market trend analysis by location and property type
- Transaction volume and price distribution analysis
- Comprehensive model evaluation with multiple metrics
- Interactive dashboards and automated reporting
- Model comparison and benchmarking

## Project Structure

```
CNN-GRU/
├── requirements.txt              # Python dependencies
├── data_preprocessing.py        # Data preprocessing module
├── gru_cnn_model.py            # GRU-CNN model implementation
├── transaction_analysis.py      # Market analysis module
├── model_evaluation.py         # Model evaluation metrics
├── main.py                     # Main execution script
└── README.md                   # This file
```

##  Installation

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd CNN-GRU
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Verify installation**:
   ```bash
   python main.py
   ```

##  Framework Components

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

##  Usage Examples

### Basic Usage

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

### Advanced Configuration

```python
# Custom model architecture
model = GRUCNNModel(input_shape=(15, 20), learning_rate=0.0005)
model.build_model(
    cnn_filters=[64, 128, 256],
    gru_units=[256, 128],
    dense_units=[256, 128, 64],
    dropout_rate=0.4
)

# Custom data preprocessing
data_dict = preprocessor.prepare_data(
    df=df,
    target_col='price',
    test_size=0.15,
    val_size=0.15,
    sequence_length=15,
    encoding_method='onehot'
)
```

##  Model Architecture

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

##  Evaluation Metrics

The framework provides comprehensive evaluation metrics:

- **MAE (Mean Absolute Error)**: Average absolute prediction error
- **RMSE (Root Mean Squared Error)**: Square root of average squared error
- **R² Score**: Coefficient of determination (0-1, higher is better)
- **MAPE (Mean Absolute Percentage Error)**: Average percentage error
- **Prediction Accuracy**: Percentage of predictions within 5%, 10%, 20% thresholds
- **Residual Analysis**: Statistical analysis of prediction errors

##  Visualization Features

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

##  Output Files

The framework generates several output files:

- `gru_cnn_real_estate_model.h5`: Trained model file
- `processed_real_estate_data.csv`: Preprocessed dataset
- `prediction_results.csv`: Model predictions and errors
- `market_analysis_report.txt`: Market trends analysis
- `model_evaluation_report.txt`: Comprehensive evaluation report

##  Customization

### Adding New Features
```python
# Add custom features to the preprocessor
class CustomPreprocessor(RealEstateDataPreprocessor):
    def add_custom_features(self, df):
        df['price_per_sqft'] = df['price'] / df['size_sqft']
        df['bedroom_bathroom_ratio'] = df['bedrooms'] / df['bathrooms']
        return df
```

### Custom Model Architecture
```python
# Create custom GRU-CNN architecture
def build_custom_model(self, input_shape):
    # Your custom architecture here
    pass
```

### Custom Evaluation Metrics
```python
# Add custom evaluation metrics
def custom_metric(self, y_true, y_pred):
    # Your custom metric calculation
    return custom_score
```

##  Performance Tips

1. **Data Quality**: Ensure clean, consistent data for best results
2. **Feature Engineering**: Add domain-specific features for better predictions
3. **Hyperparameter Tuning**: Experiment with different model configurations
4. **Regularization**: Use dropout and batch normalization to prevent overfitting
5. **Early Stopping**: Monitor validation loss to prevent overfitting

##  Contributing

Contributions are welcome! Please feel free to submit pull requests or open issues for:
- Bug fixes
- New features
- Documentation improvements
- Performance optimizations

##  License

This project is licensed under the MIT License - see the LICENSE file for details.

##  Acknowledgments

- TensorFlow/Keras for the deep learning framework
- Scikit-learn for preprocessing and evaluation utilities
- Matplotlib and Plotly for visualization capabilities
- Pandas and NumPy for data manipulation

##  Support

For questions, issues, or feature requests, please:
1. Check the existing issues
2. Create a new issue with detailed information
3. Provide sample data and error messages if applicable

---

**Happy Real Estate Analysis! ** 