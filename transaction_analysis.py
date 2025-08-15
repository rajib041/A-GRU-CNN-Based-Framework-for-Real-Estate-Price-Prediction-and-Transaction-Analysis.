import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from datetime import datetime, timedelta
import warnings
warnings.filterwarnings('ignore')

class RealEstateTransactionAnalyzer:
    """
    Comprehensive transaction analysis module for real estate data
    """
    
    def __init__(self, df):
        self.df = df.copy()
        self.analysis_results = {}
        
    def basic_statistics(self):
        """
        Calculate basic statistics for the dataset
        """
        stats = {
            'total_transactions': len(self.df),
            'average_price': self.df['price'].mean(),
            'median_price': self.df['price'].median(),
            'std_price': self.df['price'].std(),
            'min_price': self.df['price'].min(),
            'max_price': self.df['price'].max(),
            'price_range': self.df['price'].max() - self.df['price'].min()
        }
        
        self.analysis_results['basic_stats'] = stats
        return stats
    
    def location_analysis(self, location_col='location'):
        """
        Analyze real estate trends by location
        """
        if location_col not in self.df.columns:
            print(f"Location column '{location_col}' not found in dataset")
            return None
        
        location_stats = self.df.groupby(location_col).agg({
            'price': ['count', 'mean', 'median', 'std', 'min', 'max'],
            'size_sqft': ['mean', 'median'],
            'bedrooms': ['mean', 'median'],
            'bathrooms': ['mean', 'median']
        }).round(2)
        
        # Flatten column names
        location_stats.columns = ['_'.join(col).strip() for col in location_stats.columns]
        
        # Calculate price per square foot
        location_stats['price_per_sqft'] = (location_stats['price_mean'] / location_stats['size_sqft_mean']).round(2)
        
        # Calculate transaction volume
        location_stats['transaction_volume'] = location_stats['price_count']
        
        self.analysis_results['location_analysis'] = location_stats
        return location_stats
    
    def property_type_analysis(self, property_type_col='property_type'):
        """
        Analyze trends by property type
        """
        if property_type_col not in self.df.columns:
            print(f"Property type column '{property_type_col}' not found in dataset")
            return None
        
        property_stats = self.df.groupby(property_type_col).agg({
            'price': ['count', 'mean', 'median', 'std'],
            'size_sqft': ['mean', 'median'],
            'bedrooms': ['mean', 'median'],
            'bathrooms': ['mean', 'median']
        }).round(2)
        
        # Flatten column names
        property_stats.columns = ['_'.join(col).strip() for col in property_stats.columns]
        
        # Calculate price per square foot
        property_stats['price_per_sqft'] = (property_stats['price_mean'] / property_stats['size_sqft_mean']).round(2)
        
        self.analysis_results['property_type_analysis'] = property_stats
        return property_stats
    
    def price_range_analysis(self, num_bins=10):
        """
        Analyze price distribution and ranges
        """
        # Create price bins
        price_bins = pd.cut(self.df['price'], bins=num_bins, labels=False)
        self.df['price_bin'] = price_bins
        
        price_range_stats = self.df.groupby('price_bin').agg({
            'price': ['count', 'mean', 'std'],
            'size_sqft': ['mean', 'median'],
            'bedrooms': ['mean', 'median'],
            'bathrooms': ['mean', 'median']
        }).round(2)
        
        # Flatten column names
        price_range_stats.columns = ['_'.join(col).strip() for col in price_range_stats.columns]
        
        # Add price range labels
        price_ranges = pd.cut(self.df['price'], bins=num_bins)
        price_range_stats['price_range'] = price_ranges.cat.categories
        
        self.analysis_results['price_range_analysis'] = price_range_stats
        return price_range_stats
    
    def size_analysis(self, size_col='size_sqft'):
        """
        Analyze property size trends
        """
        if size_col not in self.df.columns:
            print(f"Size column '{size_col}' not found in dataset")
            return None
        
        size_stats = {
            'total_properties': len(self.df),
            'average_size': self.df[size_col].mean(),
            'median_size': self.df[size_col].median(),
            'std_size': self.df[size_col].std(),
            'min_size': self.df[size_col].min(),
            'max_size': self.df[size_col].max(),
            'size_range': self.df[size_col].max() - self.df[size_col].min()
        }
        
        # Size categories
        size_categories = pd.cut(self.df[size_col], bins=5, labels=['Small', 'Medium-Small', 'Medium', 'Medium-Large', 'Large'])
        self.df['size_category'] = size_categories
        
        size_category_stats = self.df.groupby('size_category').agg({
            'price': ['count', 'mean', 'median'],
            'bedrooms': ['mean', 'median'],
            'bathrooms': ['mean', 'median']
        }).round(2)
        
        # Flatten column names
        size_category_stats.columns = ['_'.join(col).strip() for col in size_category_stats.columns]
        
        self.analysis_results['size_analysis'] = {
            'basic_stats': size_stats,
            'category_stats': size_category_stats
        }
        
        return self.analysis_results['size_analysis']
    
    def correlation_analysis(self):
        """
        Analyze correlations between numerical features
        """
        numerical_cols = self.df.select_dtypes(include=[np.number]).columns.tolist()
        
        if len(numerical_cols) < 2:
            print("Not enough numerical columns for correlation analysis")
            return None
        
        correlation_matrix = self.df[numerical_cols].corr()
        
        self.analysis_results['correlation_analysis'] = correlation_matrix
        return correlation_matrix
    
    def market_trends_summary(self):
        """
        Generate a comprehensive market trends summary
        """
        summary = {}
        
        # Basic market overview
        basic_stats = self.basic_statistics()
        summary['market_overview'] = {
            'total_transactions': basic_stats['total_transactions'],
            'average_price': f"${basic_stats['average_price']:,.2f}",
            'median_price': f"${basic_stats['median_price']:,.2f}",
            'price_range': f"${basic_stats['price_range']:,.2f}"
        }
        
        # Location insights
        if 'location' in self.df.columns:
            location_stats = self.location_analysis()
            if location_stats is not None:
                most_expensive_location = location_stats['price_mean'].idxmax()
                most_affordable_location = location_stats['price_mean'].idxmin()
                highest_volume_location = location_stats['transaction_volume'].idxmax()
                
                summary['location_insights'] = {
                    'most_expensive_location': most_expensive_location,
                    'most_affordable_location': most_affordable_location,
                    'highest_volume_location': highest_volume_location,
                    'location_count': len(location_stats)
                }
        
        # Property type insights
        if 'property_type' in self.df.columns:
            property_stats = self.property_type_analysis()
            if property_stats is not None:
                most_expensive_type = property_stats['price_mean'].idxmax()
                most_common_type = property_stats['price_count'].idxmax()
                
                summary['property_type_insights'] = {
                    'most_expensive_type': most_expensive_type,
                    'most_common_type': most_common_type,
                    'type_count': len(property_stats)
                }
        
        # Size insights
        if 'size_sqft' in self.df.columns:
            size_analysis = self.size_analysis()
            if size_analysis is not None:
                summary['size_insights'] = {
                    'average_size_sqft': f"{size_analysis['basic_stats']['average_size']:,.0f}",
                    'median_size_sqft': f"{size_analysis['basic_stats']['median_size']:,.0f}",
                    'size_categories': len(size_analysis['category_stats'])
                }
        
        self.analysis_results['market_summary'] = summary
        return summary
    
    def plot_price_distribution(self, figsize=(12, 8)):
        """
        Plot price distribution analysis
        """
        fig, axes = plt.subplots(2, 2, figsize=figsize)
        
        # Price histogram
        axes[0, 0].hist(self.df['price'], bins=30, alpha=0.7, color='skyblue', edgecolor='black')
        axes[0, 0].set_title('Price Distribution')
        axes[0, 0].set_xlabel('Price ($)')
        axes[0, 0].set_ylabel('Frequency')
        axes[0, 0].grid(True, alpha=0.3)
        
        # Price box plot
        axes[0, 1].boxplot(self.df['price'])
        axes[0, 1].set_title('Price Box Plot')
        axes[0, 1].set_ylabel('Price ($)')
        axes[0, 1].grid(True, alpha=0.3)
        
        # Price vs Size scatter
        if 'size_sqft' in self.df.columns:
            axes[1, 0].scatter(self.df['size_sqft'], self.df['price'], alpha=0.6)
            axes[1, 0].set_title('Price vs Size')
            axes[1, 0].set_xlabel('Size (sq ft)')
            axes[1, 0].set_ylabel('Price ($)')
            axes[1, 0].grid(True, alpha=0.3)
        
        # Price vs Bedrooms
        if 'bedrooms' in self.df.columns:
            bedroom_avg = self.df.groupby('bedrooms')['price'].mean()
            axes[1, 1].bar(bedroom_avg.index, bedroom_avg.values, alpha=0.7, color='lightcoral')
            axes[1, 1].set_title('Average Price by Bedrooms')
            axes[1, 1].set_xlabel('Bedrooms')
            axes[1, 1].set_ylabel('Average Price ($)')
            axes[1, 1].grid(True, alpha=0.3)
        
        plt.tight_layout()
        plt.show()
    
    def plot_location_analysis(self, figsize=(15, 10)):
        """
        Plot location-based analysis
        """
        if 'location' not in self.df.columns:
            print("Location column not found for analysis")
            return
        
        location_stats = self.location_analysis()
        if location_stats is None:
            return
        
        fig, axes = plt.subplots(2, 2, figsize=figsize)
        
        # Average price by location
        location_stats['price_mean'].plot(kind='bar', ax=axes[0, 0], color='lightblue')
        axes[0, 0].set_title('Average Price by Location')
        axes[0, 0].set_xlabel('Location')
        axes[0, 0].set_ylabel('Average Price ($)')
        axes[0, 0].tick_params(axis='x', rotation=45)
        axes[0, 0].grid(True, alpha=0.3)
        
        # Transaction volume by location
        location_stats['transaction_volume'].plot(kind='bar', ax=axes[0, 1], color='lightgreen')
        axes[0, 1].set_title('Transaction Volume by Location')
        axes[0, 1].set_xlabel('Location')
        axes[0, 1].set_ylabel('Number of Transactions')
        axes[0, 1].tick_params(axis='x', rotation=45)
        axes[0, 1].grid(True, alpha=0.3)
        
        # Price per square foot by location
        location_stats['price_per_sqft'].plot(kind='bar', ax=axes[1, 0], color='lightcoral')
        axes[1, 0].set_title('Price per Square Foot by Location')
        axes[1, 0].set_xlabel('Location')
        axes[1, 0].set_ylabel('Price per sq ft ($)')
        axes[1, 0].tick_params(axis='x', rotation=45)
        axes[1, 0].grid(True, alpha=0.3)
        
        # Average size by location
        location_stats['size_sqft_mean'].plot(kind='bar', ax=axes[1, 1], color='gold')
        axes[1, 1].set_title('Average Size by Location')
        axes[1, 1].set_xlabel('Location')
        axes[1, 1].set_ylabel('Average Size (sq ft)')
        axes[1, 1].tick_params(axis='x', rotation=45)
        axes[1, 1].grid(True, alpha=0.3)
        
        plt.tight_layout()
        plt.show()
    
    def create_interactive_dashboard(self):
        """
        Create an interactive dashboard using Plotly
        """
        if 'location' not in self.df.columns:
            print("Location column required for interactive dashboard")
            return
        
        # Create subplots
        fig = make_subplots(
            rows=2, cols=2,
            subplot_titles=('Price Distribution', 'Price by Location', 
                          'Transaction Volume', 'Price vs Size'),
            specs=[[{"type": "histogram"}, {"type": "bar"}],
                   [{"type": "bar"}, {"type": "scatter"}]]
        )
        
        # Price distribution
        fig.add_trace(
            go.Histogram(x=self.df['price'], name='Price Distribution'),
            row=1, col=1
        )
        
        # Price by location
        location_stats = self.location_analysis()
        if location_stats is not None:
            fig.add_trace(
                go.Bar(x=location_stats.index, y=location_stats['price_mean'], 
                      name='Average Price'),
                row=1, col=2
            )
            
            # Transaction volume
            fig.add_trace(
                go.Bar(x=location_stats.index, y=location_stats['transaction_volume'], 
                      name='Transaction Volume'),
                row=2, col=1
            )
        
        # Price vs Size scatter
        if 'size_sqft' in self.df.columns:
            fig.add_trace(
                go.Scatter(x=self.df['size_sqft'], y=self.df['price'], 
                          mode='markers', name='Price vs Size'),
                row=2, col=2
            )
        
        fig.update_layout(height=800, title_text="Real Estate Market Dashboard")
        fig.show()
    
    def generate_report(self, output_file='real_estate_analysis_report.txt'):
        """
        Generate a comprehensive analysis report
        """
        report = []
        report.append("=" * 60)
        report.append("REAL ESTATE MARKET ANALYSIS REPORT")
        report.append("=" * 60)
        report.append("")
        
        # Market overview
        summary = self.market_trends_summary()
        
        report.append("MARKET OVERVIEW:")
        report.append("-" * 20)
        for key, value in summary['market_overview'].items():
            report.append(f"{key.replace('_', ' ').title()}: {value}")
        report.append("")
        
        # Location insights
        if 'location_insights' in summary:
            report.append("LOCATION INSIGHTS:")
            report.append("-" * 20)
            for key, value in summary['location_insights'].items():
                report.append(f"{key.replace('_', ' ').title()}: {value}")
            report.append("")
        
        # Property type insights
        if 'property_type_insights' in summary:
            report.append("PROPERTY TYPE INSIGHTS:")
            report.append("-" * 20)
            for key, value in summary['property_type_insights'].items():
                report.append(f"{key.replace('_', ' ').title()}: {value}")
            report.append("")
        
        # Size insights
        if 'size_insights' in summary:
            report.append("SIZE INSIGHTS:")
            report.append("-" * 20)
            for key, value in summary['size_insights'].items():
                report.append(f"{key.replace('_', ' ').title()}: {value}")
            report.append("")
        
        # Write report to file
        with open(output_file, 'w') as f:
            f.write('\n'.join(report))
        
        print(f"Analysis report saved to {output_file}")
        return report 