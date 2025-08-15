#!/usr/bin/env python3
"""
Indian Real Estate Dataset Generator
===================================

This module generates realistic Indian real estate data with:
- Indian cities and locations
- INR pricing
- Indian property types and features
- Realistic market conditions
"""

import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta

class IndianRealEstateDataset:
    """
    Generates realistic Indian real estate data
    """
    
    def __init__(self):
        # Indian cities with their approximate price ranges (in INR per sq ft)
        self.cities_data = {
            'Mumbai': {
                'avg_price_per_sqft': 25000,
                'price_variance': 0.4,
                'locations': ['Bandra West', 'Juhu', 'Andheri West', 'Powai', 'Worli', 'Colaba', 'BKC', 'Lower Parel', 'Vashi', 'Thane']
            },
            'Delhi': {
                'avg_price_per_sqft': 18000,
                'price_variance': 0.35,
                'locations': ['South Delhi', 'Gurgaon', 'Noida', 'Dwarka', 'Vasant Vihar', 'Greater Noida', 'Faridabad', 'Ghaziabad', 'Rohini', 'Pitampura']
            },
            'Bangalore': {
                'avg_price_per_sqft': 12000,
                'price_variance': 0.3,
                'locations': ['Koramangala', 'Indiranagar', 'Whitefield', 'Electronic City', 'HSR Layout', 'JP Nagar', 'Bannerghatta Road', 'Marathahalli', 'Bellandur', 'Sarjapur']
            },
            'Hyderabad': {
                'avg_price_per_sqft': 8000,
                'price_variance': 0.25,
                'locations': ['Gachibowli', 'Hitech City', 'Banjara Hills', 'Jubilee Hills', 'Madhapur', 'Kondapur', 'Manikonda', 'Kukatpally', 'Secunderabad', 'Begumpet']
            },
            'Chennai': {
                'avg_price_per_sqft': 10000,
                'price_variance': 0.3,
                'locations': ['T Nagar', 'Adyar', 'Anna Nagar', 'Velachery', 'OMR', 'Porur', 'Tambaram', 'Chromepet', 'Vadapalani', 'Kodambakkam']
            },
            'Pune': {
                'avg_price_per_sqft': 9000,
                'price_variance': 0.25,
                'locations': ['Koregaon Park', 'Kalyani Nagar', 'Viman Nagar', 'Hinjewadi', 'Wakad', 'Baner', 'Aundh', 'Kharadi', 'Magarpatta', 'Hadapsar']
            },
            'Kolkata': {
                'avg_price_per_sqft': 7000,
                'price_variance': 0.25,
                'locations': ['Salt Lake', 'New Town', 'Park Street', 'Ballygunge', 'Alipore', 'Behala', 'Howrah', 'Dum Dum', 'Lake Town', 'Rajarhat']
            },
            'Ahmedabad': {
                'avg_price_per_sqft': 6000,
                'price_variance': 0.2,
                'locations': ['Satellite', 'Vastrapur', 'Navrangpura', 'Paldi', 'Bodakdev', 'Gujarat High Court', 'Ellisbridge', 'Navrangpura', 'Law Garden', 'Ghatlodia']
            },
            'Jaipur': {
                'avg_price_per_sqft': 5000,
                'price_variance': 0.2,
                'locations': ['C-Scheme', 'Malviya Nagar', 'Raja Park', 'Vaishali Nagar', 'Sodala', 'Jagatpura', 'Mansarovar', 'Sanganer', 'Vidhyadhar Nagar', 'Jhotwara']
            },
            'Lucknow': {
                'avg_price_per_sqft': 4000,
                'price_variance': 0.2,
                'locations': ['Gomti Nagar', 'Indira Nagar', 'Aliganj', 'Mahanagar', 'Hazratganj', 'Aminabad', 'Chowk', 'Kaiserbagh', 'Nirala Nagar', 'Vikas Nagar']
            }
        }
        
        # Indian property types
        self.property_types = {
            'Apartment': {'weight': 0.6, 'avg_size': 1200, 'size_variance': 0.3},
            'Villa': {'weight': 0.15, 'avg_size': 2500, 'size_variance': 0.4},
            'Independent House': {'weight': 0.1, 'avg_size': 2000, 'size_variance': 0.35},
            'Penthouse': {'weight': 0.05, 'avg_size': 3000, 'size_variance': 0.5},
            'Studio': {'weight': 0.05, 'avg_size': 400, 'size_variance': 0.2},
            'Duplex': {'weight': 0.05, 'avg_size': 1800, 'size_variance': 0.3}
        }
        
        # Property conditions
        self.conditions = ['Excellent', 'Good', 'Average', 'Fair', 'Poor']
        
        # Amenities (Indian context)
        self.amenities = [
            'Parking', 'Security', 'Lift', 'Power Backup', 'Garden', 'Gym', 
            'Swimming Pool', 'Club House', 'Children Play Area', 'Shopping Center',
            'Hospital Nearby', 'School Nearby', 'Metro Station', 'Bus Stop',
            'Market', 'Temple Nearby', 'Mosque Nearby', 'Bank Nearby'
        ]
    
    def generate_indian_dataset(self, n_samples=5000):
        """
        Generate comprehensive Indian real estate dataset
        """
        data = []
        
        for i in range(n_samples):
            # Select city
            city = random.choice(list(self.cities_data.keys()))
            city_data = self.cities_data[city]
            location = random.choice(city_data['locations'])
            
            # Select property type
            property_type = random.choices(
                list(self.property_types.keys()),
                weights=[self.property_types[pt]['weight'] for pt in self.property_types.keys()]
            )[0]
            
            prop_data = self.property_types[property_type]
            
            # Generate size (in sq ft)
            size_sqft = max(300, int(np.random.normal(prop_data['avg_size'], prop_data['avg_size'] * prop_data['size_variance'])))
            
            # Generate bedrooms and bathrooms
            if property_type == 'Studio':
                bedrooms = 0
                bathrooms = 1
            elif property_type in ['Apartment', 'Duplex']:
                bedrooms = random.choices([1, 2, 3, 4], weights=[0.3, 0.4, 0.25, 0.05])[0]
                bathrooms = max(1, bedrooms - random.randint(0, 1))
            else:  # Villa, Independent House, Penthouse
                bedrooms = random.choices([2, 3, 4, 5, 6], weights=[0.2, 0.3, 0.3, 0.15, 0.05])[0]
                bathrooms = max(2, bedrooms - random.randint(0, 2))
            
            # Generate age
            age_years = random.choices(
                [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 15, 20, 25, 30],
                weights=[0.3, 0.2, 0.15, 0.1, 0.08, 0.05, 0.03, 0.02, 0.02, 0.01, 0.01, 0.01, 0.01, 0.01, 0.01]
            )[0]
            
            # Generate condition
            condition = random.choices(
                self.conditions,
                weights=[0.1, 0.3, 0.4, 0.15, 0.05]  # More weight to average condition
            )[0]
            
            # Calculate base price per sq ft
            base_price_per_sqft = city_data['avg_price_per_sqft']
            
            # Adjust price based on factors
            price_multiplier = 1.0
            
            # Property type adjustment
            if property_type == 'Villa':
                price_multiplier *= 1.3
            elif property_type == 'Penthouse':
                price_multiplier *= 1.5
            elif property_type == 'Independent House':
                price_multiplier *= 1.2
            elif property_type == 'Studio':
                price_multiplier *= 0.8
            
            # Age adjustment
            if age_years == 0:  # New property
                price_multiplier *= 1.1
            elif age_years > 20:
                price_multiplier *= 0.7
            elif age_years > 10:
                price_multiplier *= 0.85
            
            # Condition adjustment
            condition_multipliers = {'Excellent': 1.2, 'Good': 1.1, 'Average': 1.0, 'Fair': 0.9, 'Poor': 0.7}
            price_multiplier *= condition_multipliers[condition]
            
            # Bedrooms adjustment
            if bedrooms >= 3:
                price_multiplier *= 1.05
            
            # Add some randomness
            price_multiplier *= random.uniform(0.9, 1.1)
            
            # Calculate final price
            price_per_sqft = base_price_per_sqft * price_multiplier
            total_price = price_per_sqft * size_sqft
            
            # Generate transaction date (last 2 years)
            days_ago = random.randint(0, 730)
            transaction_date = datetime.now() - timedelta(days=days_ago)
            
            # Generate amenities (random subset)
            num_amenities = random.randint(3, min(8, len(self.amenities)))
            property_amenities = random.sample(self.amenities, num_amenities)
            
            # Create property record
            property_record = {
                'city': city,
                'location': location,
                'property_type': property_type,
                'size_sqft': size_sqft,
                'bedrooms': bedrooms,
                'bathrooms': bathrooms,
                'age_years': age_years,
                'condition': condition,
                'price_per_sqft': round(price_per_sqft, 2),
                'price': round(total_price, 2),
                'transaction_date': transaction_date.strftime('%Y-%m-%d'),
                'amenities': ', '.join(property_amenities),
                'furnished': random.choice(['Furnished', 'Semi-Furnished', 'Unfurnished']),
                'floor': random.randint(1, 25) if property_type in ['Apartment', 'Penthouse', 'Duplex'] else 1,
                'total_floors': random.randint(5, 25) if property_type in ['Apartment', 'Penthouse', 'Duplex'] else 1,
                'parking': random.choice(['Yes', 'No']),
                'security': random.choice(['Yes', 'No']),
                'lift': random.choice(['Yes', 'No']) if property_type in ['Apartment', 'Penthouse', 'Duplex'] else 'No',
                'power_backup': random.choice(['Yes', 'No']),
                'gym': random.choice(['Yes', 'No']),
                'swimming_pool': random.choice(['Yes', 'No']),
                'garden': random.choice(['Yes', 'No']),
                'club_house': random.choice(['Yes', 'No']),
                'shopping_center': random.choice(['Yes', 'No']),
                'hospital_nearby': random.choice(['Yes', 'No']),
                'school_nearby': random.choice(['Yes', 'No']),
                'metro_station': random.choice(['Yes', 'No']),
                'bus_stop': random.choice(['Yes', 'No']),
                'market': random.choice(['Yes', 'No']),
                'temple_nearby': random.choice(['Yes', 'No']),
                'mosque_nearby': random.choice(['Yes', 'No']),
                'bank_nearby': random.choice(['Yes', 'No'])
            }
            
            data.append(property_record)
        
        return pd.DataFrame(data)
    
    def save_dataset(self, filename='indian_real_estate_data.csv', n_samples=5000):
        """
        Generate and save the dataset to CSV
        """
        print(f"Generating Indian real estate dataset with {n_samples} properties...")
        df = self.generate_indian_dataset(n_samples)
        df.to_csv(filename, index=False)
        print(f"Dataset saved to {filename}")
        print(f"Dataset shape: {df.shape}")
        print(f"Price range: ₹{df['price'].min():,.2f} - ₹{df['price'].max():,.2f}")
        print(f"Cities included: {', '.join(df['city'].unique())}")
        return df

if __name__ == "__main__":
    # Generate and save the dataset
    dataset_generator = IndianRealEstateDataset()
    df = dataset_generator.save_dataset(n_samples=5000)
    
    # Display sample statistics
    print("\nSample Statistics:")
    print(f"Average price: ₹{df['price'].mean():,.2f}")
    print(f"Average price per sq ft: ₹{df['price_per_sqft'].mean():,.2f}")
    print(f"Most expensive city: {df.groupby('city')['price'].mean().idxmax()}")
    print(f"Most affordable city: {df.groupby('city')['price'].mean().idxmin()}") 