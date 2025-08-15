#!/usr/bin/env python3
"""
Simple Example: GRU-CNN Real Estate Price Prediction
====================================================

This example demonstrates the basic usage of the framework
with minimal code for quick testing and understanding.
"""

import pandas as pd
import numpy as np
from data_preprocessing import RealEstateDataPreprocessor
from gru_cnn_model import GRUCNNModel
from transaction_analysis import RealEstateTransactionAnalyzer
from model_evaluation import ModelEvaluator

def quick_example():
    """
    Quick example demonstrating the framework
    """
    print("🏠 GRU-CNN Real Estate Price Prediction - Quick Example")
    print("=" * 60)
    
    # Step 1: Generate sample data
    print("\n1. Generating sample data...")
    preprocessor = RealEstateDataPreprocessor()
    df = preprocessor.generate_sample_data(n_samples=500)
    print(f"   Generated {len(df)} properties")
    
    # Step 2: Preprocess data
    print("\n2. Preprocessing data...")
    data_dict = preprocessor.prepare_data(
        df=df,
        target_col='price',
        test_size=0.2,
        val_size=0.2,
        sequence_length=5  # Shorter sequences for quick demo
    )
    
    # Step 3: Quick market analysis
    print("\n3. Performing market analysis...")
    analyzer = RealEstateTransactionAnalyzer(df)
    basic_stats = analyzer.basic_statistics()
    print(f"   Average price: ${basic_stats['average_price']:,.2f}")
    print(f"   Total transactions: {basic_stats['total_transactions']}")
    
    # Step 4: Train model (simplified)
    print("\n4. Training GRU-CNN model...")
    input_shape = (data_dict['X_train_seq'].shape[1], data_dict['X_train_seq'].shape[2])
    model = GRUCNNModel(input_shape=input_shape, learning_rate=0.01)
    model.build_simple_model(input_shape)
    
    # Quick training with fewer epochs
    history = model.train(
        data_dict['X_train_seq'], data_dict['y_train_seq'],
        data_dict['X_val_seq'], data_dict['y_val_seq'],
        epochs=10,  # Fewer epochs for quick demo
        batch_size=32,
        patience=5,
        verbose=0  # Silent training
    )
    
    # Step 5: Evaluate model
    print("\n5. Evaluating model...")
    predictions = model.predict(data_dict['X_test_seq'])
    evaluator = ModelEvaluator(data_dict['y_test_seq'], predictions.flatten())
    
    # Print key metrics
    print(f"   R² Score: {evaluator.metrics['r2']:.4f}")
    print(f"   MAE: ${evaluator.metrics['mae']:,.2f}")
    print(f"   RMSE: ${evaluator.metrics['rmse']:,.2f}")
    
    print("\n✅ Quick example completed successfully!")
    return model, evaluator, analyzer

def custom_data_example():
    """
    Example with custom real estate data
    """
    print("\n🏠 Custom Data Example")
    print("=" * 40)
    
    # Create custom data (replace with your actual data)
    custom_data = {
        'price': [450000, 520000, 380000, 650000, 420000],
        'size_sqft': [1800, 2200, 1600, 2800, 1900],
        'bedrooms': [3, 4, 2, 5, 3],
        'bathrooms': [2, 3, 2, 4, 2],
        'age_years': [15, 8, 25, 5, 12],
        'location': ['Downtown', 'Suburb', 'Rural', 'Urban', 'Suburb'],
        'property_type': ['House', 'House', 'Condo', 'House', 'Apartment'],
        'condition': ['Good', 'Excellent', 'Fair', 'Excellent', 'Good']
    }
    
    df = pd.DataFrame(custom_data)
    print(f"Custom dataset with {len(df)} properties")
    print(df.head())
    
    # Use the same framework components
    preprocessor = RealEstateDataPreprocessor()
    analyzer = RealEstateTransactionAnalyzer(df)
    
    # Quick analysis
    basic_stats = analyzer.basic_statistics()
    print(f"\nAverage price: ${basic_stats['average_price']:,.2f}")
    
    return df

def feature_importance_example():
    """
    Example showing feature importance analysis
    """
    print("\n🔍 Feature Importance Analysis")
    print("=" * 40)
    
    # Generate data
    preprocessor = RealEstateDataPreprocessor()
    df = preprocessor.generate_sample_data(n_samples=1000)
    
    # Analyze correlations
    analyzer = RealEstateTransactionAnalyzer(df)
    correlation_matrix = analyzer.correlation_analysis()
    
    if correlation_matrix is not None:
        print("Feature correlations with price:")
        price_correlations = correlation_matrix['price'].sort_values(ascending=False)
        for feature, corr in price_correlations.items():
            if feature != 'price':
                print(f"  {feature}: {corr:.3f}")
    
    return correlation_matrix

if __name__ == "__main__":
    # Run quick example
    model, evaluator, analyzer = quick_example()
    
    # Run custom data example
    custom_df = custom_data_example()
    
    # Run feature importance example
    correlations = feature_importance_example()
    
    print("\n" + "=" * 60)
    print("🎉 All examples completed successfully!")
    print("=" * 60)
    print("\nNext steps:")
    print("1. Run 'python main.py' for the complete framework")
    print("2. Modify the examples to use your own data")
    print("3. Experiment with different model configurations")
    print("4. Check the generated reports and visualizations") 