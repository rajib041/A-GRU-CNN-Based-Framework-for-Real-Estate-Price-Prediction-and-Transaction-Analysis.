import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.metrics import mean_absolute_percentage_error
import warnings
warnings.filterwarnings('ignore')

class ModelEvaluator:
    """
    Comprehensive model evaluation class for real estate price prediction
    """
    
    def __init__(self, y_true, y_pred, feature_names=None):
        self.y_true = np.array(y_true)
        self.y_pred = np.array(y_pred)
        self.feature_names = feature_names
        self.metrics = {}
        self.calculate_metrics()
    
    def calculate_metrics(self):
        """
        Calculate all evaluation metrics
        """
        # Basic regression metrics
        self.metrics['mae'] = mean_absolute_error(self.y_true, self.y_pred)
        self.metrics['mse'] = mean_squared_error(self.y_true, self.y_pred)
        self.metrics['rmse'] = np.sqrt(self.metrics['mse'])
        self.metrics['r2'] = r2_score(self.y_true, self.y_pred)
        
        # Additional metrics
        self.metrics['mape'] = mean_absolute_percentage_error(self.y_true, self.y_pred)
        
        # Custom metrics
        self.metrics['mean_absolute_percentage_error'] = np.mean(np.abs((self.y_true - self.y_pred) / self.y_true)) * 100
        
        # Residual statistics
        residuals = self.y_true - self.y_pred
        self.metrics['residual_mean'] = np.mean(residuals)
        self.metrics['residual_std'] = np.std(residuals)
        self.metrics['residual_min'] = np.min(residuals)
        self.metrics['residual_max'] = np.max(residuals)
        
        # Prediction accuracy within different thresholds
        percentage_errors = np.abs((self.y_true - self.y_pred) / self.y_true) * 100
        self.metrics['accuracy_5_percent'] = np.mean(percentage_errors <= 5)
        self.metrics['accuracy_10_percent'] = np.mean(percentage_errors <= 10)
        self.metrics['accuracy_20_percent'] = np.mean(percentage_errors <= 20)
        
        return self.metrics
    
    def print_metrics(self):
        """
        Print all evaluation metrics in a formatted way
        """
        print("=" * 60)
        print("MODEL EVALUATION METRICS")
        print("=" * 60)
        
        print(f"Mean Absolute Error (MAE): ${self.metrics['mae']:,.2f}")
        print(f"Mean Squared Error (MSE): {self.metrics['mse']:,.2f}")
        print(f"Root Mean Squared Error (RMSE): ${self.metrics['rmse']:,.2f}")
        print(f"R² Score: {self.metrics['r2']:.4f}")
        print(f"Mean Absolute Percentage Error (MAPE): {self.metrics['mape']:.2f}%")
        print(f"Mean Absolute Percentage Error (Custom): {self.metrics['mean_absolute_percentage_error']:.2f}%")
        
        print("\nRESIDUAL STATISTICS:")
        print(f"Residual Mean: ${self.metrics['residual_mean']:,.2f}")
        print(f"Residual Standard Deviation: ${self.metrics['residual_std']:,.2f}")
        print(f"Residual Range: ${self.metrics['residual_min']:,.2f} to ${self.metrics['residual_max']:,.2f}")
        
        print("\nPREDICTION ACCURACY:")
        print(f"Predictions within 5% of actual: {self.metrics['accuracy_5_percent']:.2%}")
        print(f"Predictions within 10% of actual: {self.metrics['accuracy_10_percent']:.2%}")
        print(f"Predictions within 20% of actual: {self.metrics['accuracy_20_percent']:.2%}")
        
        print("=" * 60)
    
    def plot_evaluation_metrics(self, figsize=(15, 10)):
        """
        Create comprehensive evaluation plots
        """
        fig, axes = plt.subplots(2, 3, figsize=figsize)
        
        # 1. Predictions vs Actual
        axes[0, 0].scatter(self.y_true, self.y_pred, alpha=0.6, color='blue')
        axes[0, 0].plot([self.y_true.min(), self.y_true.max()], 
                        [self.y_true.min(), self.y_true.max()], 'r--', lw=2)
        axes[0, 0].set_xlabel('Actual Values')
        axes[0, 0].set_ylabel('Predicted Values')
        axes[0, 0].set_title('Predictions vs Actual Values')
        axes[0, 0].grid(True, alpha=0.3)
        
        # Add R² text
        axes[0, 0].text(0.05, 0.95, f'R² = {self.metrics["r2"]:.4f}', 
                        transform=axes[0, 0].transAxes, fontsize=12,
                        verticalalignment='top', bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))
        
        # 2. Residuals vs Predicted
        residuals = self.y_true - self.y_pred
        axes[0, 1].scatter(self.y_pred, residuals, alpha=0.6, color='green')
        axes[0, 1].axhline(y=0, color='r', linestyle='--')
        axes[0, 1].set_xlabel('Predicted Values')
        axes[0, 1].set_ylabel('Residuals')
        axes[0, 1].set_title('Residual Plot')
        axes[0, 1].grid(True, alpha=0.3)
        
        # 3. Residuals histogram
        axes[0, 2].hist(residuals, bins=30, alpha=0.7, color='orange', edgecolor='black')
        axes[0, 2].set_xlabel('Residuals')
        axes[0, 2].set_ylabel('Frequency')
        axes[0, 2].set_title('Residual Distribution')
        axes[0, 2].grid(True, alpha=0.3)
        
        # 4. Percentage error distribution
        percentage_errors = np.abs((self.y_true - self.y_pred) / self.y_true) * 100
        axes[1, 0].hist(percentage_errors, bins=30, alpha=0.7, color='purple', edgecolor='black')
        axes[1, 0].set_xlabel('Percentage Error (%)')
        axes[1, 0].set_ylabel('Frequency')
        axes[1, 0].set_title('Percentage Error Distribution')
        axes[1, 0].grid(True, alpha=0.3)
        
        # 5. Metrics comparison
        metric_names = ['MAE', 'RMSE', 'MAPE']
        metric_values = [self.metrics['mae'], self.metrics['rmse'], self.metrics['mape']]
        colors = ['skyblue', 'lightcoral', 'lightgreen']
        
        bars = axes[1, 1].bar(metric_names, metric_values, color=colors, alpha=0.7)
        axes[1, 1].set_title('Error Metrics Comparison')
        axes[1, 1].set_ylabel('Error Value')
        axes[1, 1].grid(True, alpha=0.3)
        
        # Add value labels on bars
        for bar, value in zip(bars, metric_values):
            height = bar.get_height()
            axes[1, 1].text(bar.get_x() + bar.get_width()/2., height,
                           f'{value:.2f}', ha='center', va='bottom')
        
        # 6. Accuracy thresholds
        thresholds = ['5%', '10%', '20%']
        accuracies = [self.metrics['accuracy_5_percent'], 
                     self.metrics['accuracy_10_percent'], 
                     self.metrics['accuracy_20_percent']]
        
        bars = axes[1, 2].bar(thresholds, accuracies, color=['gold', 'orange', 'red'], alpha=0.7)
        axes[1, 2].set_title('Prediction Accuracy by Threshold')
        axes[1, 2].set_ylabel('Accuracy')
        axes[1, 2].set_ylim(0, 1)
        axes[1, 2].grid(True, alpha=0.3)
        
        # Add percentage labels
        for bar, accuracy in zip(bars, accuracies):
            height = bar.get_height()
            axes[1, 2].text(bar.get_x() + bar.get_width()/2., height,
                           f'{accuracy:.1%}', ha='center', va='bottom')
        
        plt.tight_layout()
        plt.show()
    
    def plot_residual_analysis(self, figsize=(12, 8)):
        """
        Detailed residual analysis plots
        """
        residuals = self.y_true - self.y_pred
        
        fig, axes = plt.subplots(2, 2, figsize=figsize)
        
        # 1. Residuals vs Actual
        axes[0, 0].scatter(self.y_true, residuals, alpha=0.6, color='blue')
        axes[0, 0].axhline(y=0, color='r', linestyle='--')
        axes[0, 0].set_xlabel('Actual Values')
        axes[0, 0].set_ylabel('Residuals')
        axes[0, 0].set_title('Residuals vs Actual Values')
        axes[0, 0].grid(True, alpha=0.3)
        
        # 2. Q-Q plot for residuals
        from scipy import stats
        stats.probplot(residuals, dist="norm", plot=axes[0, 1])
        axes[0, 1].set_title('Q-Q Plot of Residuals')
        axes[0, 1].grid(True, alpha=0.3)
        
        # 3. Residuals histogram with normal curve
        axes[1, 0].hist(residuals, bins=30, density=True, alpha=0.7, color='lightblue', edgecolor='black')
        
        # Add normal curve
        x = np.linspace(residuals.min(), residuals.max(), 100)
        normal_curve = stats.norm.pdf(x, np.mean(residuals), np.std(residuals))
        axes[1, 0].plot(x, normal_curve, 'r-', lw=2, label='Normal Distribution')
        axes[1, 0].set_xlabel('Residuals')
        axes[1, 0].set_ylabel('Density')
        axes[1, 0].set_title('Residual Distribution vs Normal')
        axes[1, 0].legend()
        axes[1, 0].grid(True, alpha=0.3)
        
        # 4. Residuals box plot
        axes[1, 1].boxplot(residuals)
        axes[1, 1].set_title('Residuals Box Plot')
        axes[1, 1].set_ylabel('Residuals')
        axes[1, 1].grid(True, alpha=0.3)
        
        plt.tight_layout()
        plt.show()
    
    def create_evaluation_report(self, output_file='model_evaluation_report.txt'):
        """
        Generate a comprehensive evaluation report
        """
        report = []
        report.append("=" * 60)
        report.append("MODEL EVALUATION REPORT")
        report.append("=" * 60)
        report.append("")
        
        # Basic metrics
        report.append("BASIC METRICS:")
        report.append("-" * 20)
        report.append(f"Mean Absolute Error (MAE): ${self.metrics['mae']:,.2f}")
        report.append(f"Mean Squared Error (MSE): {self.metrics['mse']:,.2f}")
        report.append(f"Root Mean Squared Error (RMSE): ${self.metrics['rmse']:,.2f}")
        report.append(f"R² Score: {self.metrics['r2']:.4f}")
        report.append(f"Mean Absolute Percentage Error (MAPE): {self.metrics['mape']:.2f}%")
        report.append("")
        
        # Residual statistics
        report.append("RESIDUAL STATISTICS:")
        report.append("-" * 20)
        report.append(f"Residual Mean: ${self.metrics['residual_mean']:,.2f}")
        report.append(f"Residual Standard Deviation: ${self.metrics['residual_std']:,.2f}")
        report.append(f"Residual Range: ${self.metrics['residual_min']:,.2f} to ${self.metrics['residual_max']:,.2f}")
        report.append("")
        
        # Prediction accuracy
        report.append("PREDICTION ACCURACY:")
        report.append("-" * 20)
        report.append(f"Predictions within 5% of actual: {self.metrics['accuracy_5_percent']:.2%}")
        report.append(f"Predictions within 10% of actual: {self.metrics['accuracy_10_percent']:.2%}")
        report.append(f"Predictions within 20% of actual: {self.metrics['accuracy_20_percent']:.2%}")
        report.append("")
        
        # Model interpretation
        report.append("MODEL INTERPRETATION:")
        report.append("-" * 20)
        if self.metrics['r2'] >= 0.9:
            report.append("Excellent model performance (R² ≥ 0.9)")
        elif self.metrics['r2'] >= 0.8:
            report.append("Good model performance (R² ≥ 0.8)")
        elif self.metrics['r2'] >= 0.7:
            report.append("Fair model performance (R² ≥ 0.7)")
        else:
            report.append("Poor model performance (R² < 0.7)")
        
        if self.metrics['mape'] <= 10:
            report.append("Low prediction error (MAPE ≤ 10%)")
        elif self.metrics['mape'] <= 20:
            report.append("Moderate prediction error (MAPE ≤ 20%)")
        else:
            report.append("High prediction error (MAPE > 20%)")
        
        # Write report to file
        with open(output_file, 'w') as f:
            f.write('\n'.join(report))
        
        print(f"Evaluation report saved to {output_file}")
        return report
    
    def compare_models(self, model_results, model_names):
        """
        Compare multiple models
        """
        comparison_data = []
        
        for i, (y_true, y_pred) in enumerate(model_results):
            evaluator = ModelEvaluator(y_true, y_pred)
            comparison_data.append({
                'Model': model_names[i],
                'MAE': evaluator.metrics['mae'],
                'RMSE': evaluator.metrics['rmse'],
                'R²': evaluator.metrics['r2'],
                'MAPE': evaluator.metrics['mape'],
                'Accuracy_10%': evaluator.metrics['accuracy_10_percent']
            })
        
        comparison_df = pd.DataFrame(comparison_data)
        
        # Create comparison plot
        fig, axes = plt.subplots(2, 2, figsize=(15, 10))
        
        # MAE comparison
        axes[0, 0].bar(comparison_df['Model'], comparison_df['MAE'], color='skyblue', alpha=0.7)
        axes[0, 0].set_title('MAE Comparison')
        axes[0, 0].set_ylabel('MAE')
        axes[0, 0].tick_params(axis='x', rotation=45)
        axes[0, 0].grid(True, alpha=0.3)
        
        # RMSE comparison
        axes[0, 1].bar(comparison_df['Model'], comparison_df['RMSE'], color='lightcoral', alpha=0.7)
        axes[0, 1].set_title('RMSE Comparison')
        axes[0, 1].set_ylabel('RMSE')
        axes[0, 1].tick_params(axis='x', rotation=45)
        axes[0, 1].grid(True, alpha=0.3)
        
        # R² comparison
        axes[1, 0].bar(comparison_df['Model'], comparison_df['R²'], color='lightgreen', alpha=0.7)
        axes[1, 0].set_title('R² Comparison')
        axes[1, 0].set_ylabel('R²')
        axes[1, 0].tick_params(axis='x', rotation=45)
        axes[1, 0].grid(True, alpha=0.3)
        
        # MAPE comparison
        axes[1, 1].bar(comparison_df['Model'], comparison_df['MAPE'], color='gold', alpha=0.7)
        axes[1, 1].set_title('MAPE Comparison')
        axes[1, 1].set_ylabel('MAPE (%)')
        axes[1, 1].tick_params(axis='x', rotation=45)
        axes[1, 1].grid(True, alpha=0.3)
        
        plt.tight_layout()
        plt.show()
        
        return comparison_df 