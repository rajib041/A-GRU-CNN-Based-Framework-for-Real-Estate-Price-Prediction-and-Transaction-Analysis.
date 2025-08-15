#!/usr/bin/env python3
"""
GRU-CNN Real Estate Price Prediction and Transaction Analysis Framework
=====================================================================

This script demonstrates the complete framework for:
1. Data preprocessing for real estate data
2. GRU-CNN model training and prediction
3. Transaction analysis and market insights
4. Comprehensive model evaluation

Author: AI Assistant
Date: 2024
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import warnings
warnings.filterwarnings('ignore')

# Import our custom modules
from data_preprocessing import RealEstateDataPreprocessor
from gru_cnn_model import GRUCNNModel
from transaction_analysis import RealEstateTransactionAnalyzer
from model_evaluation import ModelEvaluator

def main():
    """
    Main execution function demonstrating the complete framework
    """
    print("=" * 80)
    print("GRU-CNN REAL ESTATE PRICE PREDICTION & TRANSACTION ANALYSIS FRAMEWORK")
    print("=" * 80)
    print()
    
    # Step 1: Data Generation and Preprocessing
    print("STEP 1: DATA PREPROCESSING")
    print("-" * 40)
    
    # Initialize preprocessor
    preprocessor = RealEstateDataPreprocessor()
    
    # Generate sample data
    print("Generating sample real estate data...")
    df = preprocessor.generate_sample_data(n_samples=2000)
    print(f"Generated {len(df)} sample properties")
    print(f"Data shape: {df.shape}")
    print(f"Columns: {list(df.columns)}")
    print()
    
    # Display basic statistics
    print("Sample data statistics:")
    print(df.describe())
    print()
    
    # Prepare data for modeling
    print("Preparing data for modeling...")
    data_dict = preprocessor.prepare_data(
        df=df,
        target_col='price',
        test_size=0.2,
        val_size=0.2,
        sequence_length=10,
        encoding_method='label'
    )
    
    print(f"Training set size: {len(data_dict['X_train'])}")
    print(f"Validation set size: {len(data_dict['X_val'])}")
    print(f"Test set size: {len(data_dict['X_test'])}")
    print(f"Number of features: {len(data_dict['feature_names'])}")
    print()
    
    # Step 2: Transaction Analysis
    print("STEP 2: TRANSACTION ANALYSIS")
    print("-" * 40)
    
    # Initialize analyzer
    analyzer = RealEstateTransactionAnalyzer(df)
    
    # Perform comprehensive analysis
    print("Performing transaction analysis...")
    
    # Basic statistics
    basic_stats = analyzer.basic_statistics()
    print("Basic Market Statistics:")
    for key, value in basic_stats.items():
        if 'price' in key:
            print(f"  {key.replace('_', ' ').title()}: ${value:,.2f}")
        else:
            print(f"  {key.replace('_', ' ').title()}: {value}")
    print()
    
    # Location analysis
    location_stats = analyzer.location_analysis()
    if location_stats is not None:
        print("Location Analysis:")
        print(location_stats[['price_mean', 'transaction_volume', 'price_per_sqft']].round(2))
        print()
    
    # Property type analysis
    property_stats = analyzer.property_type_analysis()
    if property_stats is not None:
        print("Property Type Analysis:")
        print(property_stats[['price_mean', 'price_count', 'price_per_sqft']].round(2))
        print()
    
    # Market trends summary
    market_summary = analyzer.market_trends_summary()
    print("Market Trends Summary:")
    for category, insights in market_summary.items():
        print(f"\n{category.replace('_', ' ').title()}:")
        for key, value in insights.items():
            print(f"  {key.replace('_', ' ').title()}: {value}")
    print()
    
    # Generate analysis report
    analyzer.generate_report('market_analysis_report.txt')
    
    # Step 3: GRU-CNN Model Training
    print("STEP 3: GRU-CNN MODEL TRAINING")
    print("-" * 40)
    
    # Get sequence data for GRU model
    X_train_seq = data_dict['X_train_seq']
    y_train_seq = data_dict['y_train_seq']
    X_val_seq = data_dict['X_val_seq']
    y_val_seq = data_dict['y_val_seq']
    X_test_seq = data_dict['X_test_seq']
    y_test_seq = data_dict['y_test_seq']
    
    print(f"Training sequences shape: {X_train_seq.shape}")
    print(f"Validation sequences shape: {X_val_seq.shape}")
    print(f"Test sequences shape: {X_test_seq.shape}")
    print()
    
    # Initialize and build GRU-CNN model
    print("Building GRU-CNN model...")
    input_shape = (X_train_seq.shape[1], X_train_seq.shape[2])
    model = GRUCNNModel(input_shape=input_shape, learning_rate=0.001)
    
    # Build the model (using simpler architecture for demonstration)
    model.build_simple_model(input_shape)
    
    # Display model summary
    print("Model Architecture:")
    model.model.summary()
    print()
    
    # Train the model
    print("Training GRU-CNN model...")
    history = model.train(
        X_train_seq, y_train_seq,
        X_val_seq, y_val_seq,
        epochs=50,
        batch_size=32,
        patience=10,
        verbose=1
    )
    
    # Plot training history
    print("Plotting training history...")
    model.plot_training_history()
    
    # Step 4: Model Evaluation
    print("STEP 4: MODEL EVALUATION")
    print("-" * 40)
    
    # Make predictions
    print("Making predictions on test set...")
    predictions = model.predict(X_test_seq)
    
    # Evaluate model
    print("Evaluating model performance...")
    evaluator = ModelEvaluator(y_test_seq, predictions.flatten())
    evaluator.print_metrics()
    
    # Plot evaluation metrics
    print("Generating evaluation plots...")
    evaluator.plot_evaluation_metrics()
    evaluator.plot_residual_analysis()
    
    # Generate evaluation report
    evaluator.create_evaluation_report('model_evaluation_report.txt')
    
    # Step 5: Additional Analysis and Visualization
    print("STEP 5: ADDITIONAL ANALYSIS & VISUALIZATION")
    print("-" * 40)
    
    # Plot transaction analysis
    print("Generating transaction analysis plots...")
    analyzer.plot_price_distribution()
    analyzer.plot_location_analysis()
    
    # Create interactive dashboard
    print("Creating interactive dashboard...")
    analyzer.create_interactive_dashboard()
    
    # Correlation analysis
    print("Performing correlation analysis...")
    correlation_matrix = analyzer.correlation_analysis()
    if correlation_matrix is not None:
        print("Feature Correlation Matrix:")
        print(correlation_matrix.round(3))
        
        # Plot correlation heatmap
        plt.figure(figsize=(10, 8))
        sns.heatmap(correlation_matrix, annot=True, cmap='coolwarm', center=0,
                   square=True, linewidths=0.5)
        plt.title('Feature Correlation Heatmap')
        plt.tight_layout()
        plt.show()
    
    # Step 6: Model Comparison (if multiple models)
    print("STEP 6: MODEL COMPARISON")
    print("-" * 40)
    
    # For demonstration, let's create a simple baseline model
    print("Creating baseline model for comparison...")
    from sklearn.linear_model import LinearRegression
    from sklearn.ensemble import RandomForestRegressor
    
    # Linear Regression baseline
    lr_model = LinearRegression()
    lr_model.fit(data_dict['X_train'], data_dict['y_train'])
    lr_predictions = lr_model.predict(data_dict['X_test'])
    
    # Random Forest baseline
    rf_model = RandomForestRegressor(n_estimators=100, random_state=42)
    rf_model.fit(data_dict['X_train'], data_dict['y_train'])
    rf_predictions = rf_model.predict(data_dict['X_test'])
    
    # Compare models
    model_results = [
        (data_dict['y_test'], lr_predictions),
        (data_dict['y_test'], rf_predictions),
        (y_test_seq, predictions.flatten())
    ]
    model_names = ['Linear Regression', 'Random Forest', 'GRU-CNN']
    
    print("Comparing model performance...")
    comparison_df = evaluator.compare_models(model_results, model_names)
    print("\nModel Comparison Summary:")
    print(comparison_df.round(4))
    
    # Step 7: Save Results
    print("STEP 7: SAVING RESULTS")
    print("-" * 40)
    
    # Save model
    model.save_model('gru_cnn_real_estate_model.h5')
    
    # Save processed data
    df.to_csv('processed_real_estate_data.csv', index=False)
    
    # Save predictions
    results_df = pd.DataFrame({
        'actual_price': y_test_seq,
        'predicted_price': predictions.flatten(),
        'absolute_error': np.abs(y_test_seq - predictions.flatten()),
        'percentage_error': np.abs((y_test_seq - predictions.flatten()) / y_test_seq) * 100
    })
    results_df.to_csv('prediction_results.csv', index=False)
    
    print("Results saved:")
    print("- Model: gru_cnn_real_estate_model.h5")
    print("- Processed data: processed_real_estate_data.csv")
    print("- Predictions: prediction_results.csv")
    print("- Market analysis: market_analysis_report.txt")
    print("- Model evaluation: model_evaluation_report.txt")
    
    # Final Summary
    print("\n" + "=" * 80)
    print("FRAMEWORK EXECUTION COMPLETE")
    print("=" * 80)
    print()
    print("Framework Components Successfully Implemented:")
    print("✓ GRU-CNN model for real estate price prediction")
    print("✓ Data preprocessing with normalization and encoding")
    print("✓ Transaction analysis with market insights")
    print("✓ Comprehensive model evaluation (MAE, RMSE, R²)")
    print("✓ Interactive visualizations and reports")
    print("✓ Model comparison and benchmarking")
    print()
    print("Key Features:")
    print("- Hybrid GRU-CNN architecture for temporal and spatial feature learning")
    print("- Automatic handling of numerical and categorical features")
    print("- Market trend analysis by location and property type")
    print("- Comprehensive evaluation metrics and visualizations")
    print("- Interactive dashboards for data exploration")
    print("- Automated report generation")
    print()
    print("The framework is ready for real estate price prediction and market analysis!")

if __name__ == "__main__":
    main() 