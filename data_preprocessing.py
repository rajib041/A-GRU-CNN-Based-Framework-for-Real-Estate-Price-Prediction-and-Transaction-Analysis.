import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler, LabelEncoder, OneHotEncoder
from sklearn.model_selection import train_test_split
from sklearn.impute import SimpleImputer
import warnings
warnings.filterwarnings('ignore')

class RealEstateDataPreprocessor:
    """
    Comprehensive data preprocessing class for real estate data
    """
    
    def __init__(self):
        self.scaler = StandardScaler()
        self.label_encoders = {}
        self.onehot_encoder = OneHotEncoder(sparse=False, handle_unknown='ignore')
        self.imputer = SimpleImputer(strategy='median')
        self.categorical_features = []
        self.numerical_features = []
        self.is_fitted = False
        
    def identify_feature_types(self, df):
        """
        Automatically identify numerical and categorical features
        """
        self.numerical_features = df.select_dtypes(include=[np.number]).columns.tolist()
        self.categorical_features = df.select_dtypes(include=['object', 'category']).columns.tolist()
        
        # Remove target variable from numerical features if present
        if 'price' in self.numerical_features:
            self.numerical_features.remove('price')
        if 'Price' in self.numerical_features:
            self.numerical_features.remove('Price')
            
        return self.numerical_features, self.categorical_features
    
    def handle_missing_values(self, df):
        """
        Handle missing values in the dataset
        """
        # For numerical features, use median imputation
        if self.numerical_features:
            df[self.numerical_features] = self.imputer.fit_transform(df[self.numerical_features])
        
        # For categorical features, use mode imputation
        for col in self.categorical_features:
            if df[col].isnull().sum() > 0:
                mode_value = df[col].mode()[0]
                df[col].fillna(mode_value, inplace=True)
        
        return df
    
    def encode_categorical_features(self, df, method='label'):
        """
        Encode categorical features using label encoding or one-hot encoding
        """
        if method == 'label':
            for col in self.categorical_features:
                if col not in self.label_encoders:
                    self.label_encoders[col] = LabelEncoder()
                    df[col] = self.label_encoders[col].fit_transform(df[col])
                else:
                    df[col] = self.label_encoders[col].transform(df[col])
        
        elif method == 'onehot':
            if self.categorical_features:
                # Fit one-hot encoder if not already fitted
                if not self.is_fitted:
                    self.onehot_encoder.fit(df[self.categorical_features])
                    self.is_fitted = True
                
                # Transform categorical features
                encoded_features = self.onehot_encoder.transform(df[self.categorical_features])
                feature_names = self.onehot_encoder.get_feature_names_out(self.categorical_features)
                
                # Create DataFrame with encoded features
                encoded_df = pd.DataFrame(encoded_features, columns=feature_names, index=df.index)
                
                # Drop original categorical columns and concatenate encoded features
                df = df.drop(columns=self.categorical_features)
                df = pd.concat([df, encoded_df], axis=1)
        
        return df
    
    def normalize_numerical_features(self, df):
        """
        Normalize numerical features using StandardScaler
        """
        if self.numerical_features:
            df[self.numerical_features] = self.scaler.fit_transform(df[self.numerical_features])
        
        return df
    
    def create_sequences(self, df, sequence_length=10, target_col='price'):
        """
        Create sequences for GRU model
        """
        sequences = []
        targets = []
        
        for i in range(len(df) - sequence_length):
            seq = df.iloc[i:i+sequence_length].values
            target = df.iloc[i+sequence_length][target_col]
            sequences.append(seq)
            targets.append(target)
        
        return np.array(sequences), np.array(targets)
    
    def prepare_data(self, df, target_col='price', test_size=0.2, val_size=0.2, 
                    sequence_length=10, encoding_method='label'):
        """
        Complete data preprocessing pipeline
        """
        # Make a copy to avoid modifying original data
        df_processed = df.copy()
        
        # Identify feature types
        self.identify_feature_types(df_processed)
        
        # Handle missing values
        df_processed = self.handle_missing_values(df_processed)
        
        # Encode categorical features
        df_processed = self.encode_categorical_features(df_processed, method=encoding_method)
        
        # Separate features and target
        if target_col in df_processed.columns:
            X = df_processed.drop(columns=[target_col])
            y = df_processed[target_col]
        else:
            raise ValueError(f"Target column '{target_col}' not found in dataset")
        
        # Normalize numerical features
        X = self.normalize_numerical_features(X)
        
        # Split data
        X_temp, X_test, y_temp, y_test = train_test_split(X, y, test_size=test_size, random_state=42)
        X_train, X_val, y_train, y_val = train_test_split(X_temp, y_temp, test_size=val_size, random_state=42)
        
        # Create sequences for GRU model
        X_train_seq, y_train_seq = self.create_sequences(
            pd.concat([X_train, y_train], axis=1), sequence_length, target_col
        )
        X_val_seq, y_val_seq = self.create_sequences(
            pd.concat([X_val, y_val], axis=1), sequence_length, target_col
        )
        X_test_seq, y_test_seq = self.create_sequences(
            pd.concat([X_test, y_test], axis=1), sequence_length, target_col
        )
        
        return {
            'X_train': X_train,
            'X_val': X_val,
            'X_test': X_test,
            'y_train': y_train,
            'y_val': y_val,
            'y_test': y_test,
            'X_train_seq': X_train_seq,
            'X_val_seq': X_val_seq,
            'X_test_seq': X_test_seq,
            'y_train_seq': y_train_seq,
            'y_val_seq': y_val_seq,
            'y_test_seq': y_test_seq,
            'feature_names': X.columns.tolist()
        }
    
    def generate_sample_data(self, n_samples=1000):
        """
        Generate sample Indian real estate data for testing
        """
        try:
            from indian_real_estate_dataset import IndianRealEstateDataset
            
            # Use the Indian dataset generator
            dataset_generator = IndianRealEstateDataset()
            df = dataset_generator.generate_indian_dataset(n_samples)
            
            # Select relevant columns for the model
            selected_columns = [
                'city', 'location', 'property_type', 'size_sqft', 'bedrooms', 
                'bathrooms', 'age_years', 'condition', 'price', 'price_per_sqft'
            ]
            
            return df[selected_columns]
        except ImportError:
            # Fallback to basic data generation if Indian dataset module is not available
            np.random.seed(42)
            
            # Indian cities and property types
            cities = ['Mumbai', 'Delhi', 'Bangalore', 'Hyderabad', 'Chennai', 'Pune', 'Kolkata', 'Ahmedabad', 'Jaipur', 'Lucknow']
            property_types = ['Apartment', 'Villa', 'Independent House', 'Penthouse', 'Studio', 'Duplex']
            conditions = ['Excellent', 'Good', 'Average', 'Fair', 'Poor']
            
            data = []
            for i in range(n_samples):
                city = np.random.choice(cities)
                property_type = np.random.choice(property_types)
                size_sqft = np.random.normal(1200, 500)
                bedrooms = np.random.randint(1, 5)
                bathrooms = np.random.randint(1, 4)
                age_years = np.random.randint(0, 30)
                condition = np.random.choice(conditions)
                
                # Indian price calculation (in INR)
                base_price_per_sqft = {
                    'Mumbai': 25000, 'Delhi': 18000, 'Bangalore': 12000, 'Hyderabad': 8000,
                    'Chennai': 10000, 'Pune': 9000, 'Kolkata': 7000, 'Ahmedabad': 6000,
                    'Jaipur': 5000, 'Lucknow': 4000
                }
                
                price_per_sqft = base_price_per_sqft[city] * (1 + np.random.normal(0, 0.2))
                total_price = price_per_sqft * size_sqft
                
                data.append({
                    'city': city,
                    'location': f'Area_{i % 10}',
                    'property_type': property_type,
                    'size_sqft': max(300, int(size_sqft)),
                    'bedrooms': bedrooms,
                    'bathrooms': bathrooms,
                    'age_years': age_years,
                    'condition': condition,
                    'price': max(500000, int(total_price)),
                    'price_per_sqft': round(price_per_sqft, 2)
                })
            
            return pd.DataFrame(data)
    
    def prepare_single_prediction(self, df):
        """
        Prepare a single property for prediction
        """
        # Make a copy to avoid modifying original data
        df_processed = df.copy()
        
        # Map column names to match our expected format
        column_mapping = {
            'size': 'size_sqft',
            'age': 'age_years',
            'property_type': 'property_type'
        }
        
        # Rename columns if needed
        for old_col, new_col in column_mapping.items():
            if old_col in df_processed.columns and new_col not in df_processed.columns:
                df_processed = df_processed.rename(columns={old_col: new_col})
        
        # Identify feature types
        self.identify_feature_types(df_processed)
        
        # Handle missing values
        df_processed = self.handle_missing_values(df_processed)
        
        # Encode categorical features
        df_processed = self.encode_categorical_features(df_processed, method='label')
        
        # Normalize numerical features
        df_processed = self.normalize_numerical_features(df_processed)
        
        # Convert to numpy array and reshape for model input
        X = df_processed.values.reshape(1, -1)
        
        return X 