"""
Configuration file for GRU-CNN Real Estate Price Prediction Framework
===================================================================

This file contains all configurable parameters for the framework.
Modify these values to customize the behavior of the framework.
"""

# Data Configuration
DATA_CONFIG = {
    'sample_size': 2000,              # Number of sample properties to generate
    'test_size': 0.2,                 # Test set proportion
    'val_size': 0.2,                  # Validation set proportion
    'sequence_length': 10,            # Length of sequences for GRU model
    'encoding_method': 'label',       # 'label' or 'onehot' encoding
    'target_column': 'price',         # Target variable column name
    'random_state': 42                # Random seed for reproducibility
}

# Model Configuration
MODEL_CONFIG = {
    'learning_rate': 0.001,           # Learning rate for optimizer
    'batch_size': 32,                 # Batch size for training
    'epochs': 100,                    # Maximum number of training epochs
    'patience': 15,                   # Early stopping patience
    'dropout_rate': 0.3,              # Dropout rate for regularization
    
    # CNN Configuration
    'cnn_filters': [64, 128, 256],   # Number of filters in CNN layers
    'cnn_kernel_size': 3,            # Kernel size for CNN layers
    'cnn_activation': 'relu',         # Activation function for CNN
    
    # GRU Configuration
    'gru_units': [128, 64],          # Number of units in GRU layers
    'gru_dropout': 0.3,              # Dropout rate for GRU layers
    'gru_recurrent_dropout': 0.3,    # Recurrent dropout for GRU
    
    # Dense Configuration
    'dense_units': [128, 64],        # Number of units in dense layers
    'dense_activation': 'relu',       # Activation function for dense layers
    
    # Model Architecture Options
    'use_batch_norm': True,           # Whether to use batch normalization
    'use_dropout': True,              # Whether to use dropout
    'use_early_stopping': True,       # Whether to use early stopping
    'use_lr_reduction': True          # Whether to use learning rate reduction
}

# Training Configuration
TRAINING_CONFIG = {
    'verbose': 1,                     # Training verbosity (0=silent, 1=progress, 2=detailed)
    'shuffle': True,                  # Whether to shuffle training data
    'validation_split': 0.2,          # Validation split for training
    'class_weight': None,             # Class weights for imbalanced data
    
    # Callbacks Configuration
    'save_best_model': True,          # Whether to save the best model
    'model_save_path': 'best_model.h5',  # Path to save the best model
    'monitor_metric': 'val_loss',     # Metric to monitor for callbacks
    'mode': 'min',                    # Mode for monitoring ('min' for loss, 'max' for accuracy)
    
    # Learning Rate Configuration
    'lr_reduction_factor': 0.5,       # Factor to reduce learning rate
    'lr_reduction_patience': 10,      # Patience for learning rate reduction
    'min_lr': 1e-7                   # Minimum learning rate
}

# Evaluation Configuration
EVALUATION_CONFIG = {
    'metrics': ['mae', 'rmse', 'r2', 'mape'],  # Metrics to calculate
    'plot_figsize': (15, 10),        # Figure size for evaluation plots
    'save_plots': True,               # Whether to save evaluation plots
    'plot_format': 'png',             # Format for saved plots
    
    # Thresholds for accuracy calculation
    'accuracy_thresholds': [5, 10, 20],  # Percentage thresholds for accuracy
    
    # Report Configuration
    'generate_reports': True,         # Whether to generate evaluation reports
    'report_format': 'txt'            # Format for reports
}

# Analysis Configuration
ANALYSIS_CONFIG = {
    'location_column': 'location',    # Column name for location analysis
    'property_type_column': 'property_type',  # Column name for property type
    'size_column': 'size_sqft',       # Column name for size analysis
    
    # Visualization Configuration
    'plot_style': 'seaborn',          # Plot style ('default', 'seaborn', 'ggplot')
    'color_palette': 'viridis',       # Color palette for plots
    'figure_dpi': 300,                # DPI for saved figures
    
    # Dashboard Configuration
    'create_dashboard': True,         # Whether to create interactive dashboard
    'dashboard_height': 800,          # Height of dashboard
    'dashboard_width': 1200           # Width of dashboard
}

# Feature Engineering Configuration
FEATURE_CONFIG = {
    'create_price_per_sqft': True,    # Whether to create price per square foot feature
    'create_bedroom_bathroom_ratio': True,  # Whether to create bedroom/bathroom ratio
    'create_age_categories': True,    # Whether to create age categories
    'create_size_categories': True,   # Whether to create size categories
    
    # Feature scaling
    'scale_numerical_features': True,  # Whether to scale numerical features
    'scale_method': 'standard',       # Scaling method ('standard', 'minmax', 'robust')
    
    # Feature selection
    'use_feature_selection': False,   # Whether to use feature selection
    'feature_selection_method': 'correlation',  # Feature selection method
    'correlation_threshold': 0.8      # Correlation threshold for feature selection
}

# Output Configuration
OUTPUT_CONFIG = {
    'save_model': True,               # Whether to save the trained model
    'model_filename': 'gru_cnn_real_estate_model.h5',  # Model filename
    
    'save_data': True,                # Whether to save processed data
    'data_filename': 'processed_real_estate_data.csv',  # Data filename
    
    'save_predictions': True,         # Whether to save predictions
    'predictions_filename': 'prediction_results.csv',  # Predictions filename
    
    'save_reports': True,             # Whether to save analysis reports
    'market_report_filename': 'market_analysis_report.txt',  # Market report filename
    'evaluation_report_filename': 'model_evaluation_report.txt',  # Evaluation report filename
    
    'output_directory': './output',   # Output directory for all files
    'create_output_dir': True         # Whether to create output directory if it doesn't exist
}

# Logging Configuration
LOGGING_CONFIG = {
    'log_level': 'INFO',              # Logging level ('DEBUG', 'INFO', 'WARNING', 'ERROR')
    'log_to_file': True,              # Whether to log to file
    'log_filename': 'framework.log',  # Log filename
    'log_format': '%(asctime)s - %(name)s - %(levelname)s - %(message)s'  # Log format
}

# Performance Configuration
PERFORMANCE_CONFIG = {
    'use_gpu': True,                  # Whether to use GPU if available
    'gpu_memory_growth': True,        # Whether to allow GPU memory growth
    'mixed_precision': False,         # Whether to use mixed precision training
    
    # Parallel processing
    'n_jobs': -1,                     # Number of jobs for parallel processing (-1 for all)
    'use_multiprocessing': True,      # Whether to use multiprocessing
    
    # Memory optimization
    'batch_size_auto': True,          # Whether to automatically adjust batch size
    'max_memory_usage': 0.8          # Maximum memory usage (0.0 to 1.0)
}

# Validation Configuration
VALIDATION_CONFIG = {
    'cross_validation': False,         # Whether to use cross-validation
    'cv_folds': 5,                    # Number of cross-validation folds
    'stratified_cv': False,           # Whether to use stratified cross-validation
    
    # Model validation
    'validation_metrics': ['mae', 'rmse', 'r2'],  # Metrics for validation
    'validation_threshold': 0.7,      # Minimum R² score for model acceptance
    
    # Data validation
    'validate_data_quality': True,    # Whether to validate data quality
    'min_data_points': 100,           # Minimum number of data points required
    'max_missing_percentage': 0.1     # Maximum percentage of missing values allowed
}

# All configurations combined
FRAMEWORK_CONFIG = {
    'data': DATA_CONFIG,
    'model': MODEL_CONFIG,
    'training': TRAINING_CONFIG,
    'evaluation': EVALUATION_CONFIG,
    'analysis': ANALYSIS_CONFIG,
    'feature': FEATURE_CONFIG,
    'output': OUTPUT_CONFIG,
    'logging': LOGGING_CONFIG,
    'performance': PERFORMANCE_CONFIG,
    'validation': VALIDATION_CONFIG
}

def get_config():
    """
    Get the complete configuration dictionary
    """
    return FRAMEWORK_CONFIG

def update_config(new_config):
    """
    Update the configuration with new values
    
    Args:
        new_config (dict): Dictionary containing new configuration values
    """
    global FRAMEWORK_CONFIG
    
    for category, values in new_config.items():
        if category in FRAMEWORK_CONFIG:
            FRAMEWORK_CONFIG[category].update(values)
        else:
            FRAMEWORK_CONFIG[category] = values

def print_config():
    """
    Print the current configuration
    """
    import json
    print("Current Framework Configuration:")
    print("=" * 50)
    print(json.dumps(FRAMEWORK_CONFIG, indent=2, default=str))

if __name__ == "__main__":
    # Example of how to use the configuration
    print_config()
    
    # Example of updating configuration
    new_config = {
        'data': {
            'sample_size': 3000,
            'sequence_length': 15
        },
        'model': {
            'learning_rate': 0.0005,
            'epochs': 150
        }
    }
    
    print("\nUpdating configuration...")
    update_config(new_config)
    print_config() 