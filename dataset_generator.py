import pandas as pd
import numpy as np
import os

# Get the directory where the script is located
script_dir = os.path.dirname(os.path.abspath(__file__))

def generate_house_data(n_samples=1000, output_name='house_data.csv'):
    np.random.seed(42)
    output_path = os.path.join(script_dir, output_name)
    
    # Features
    sqft_living = np.random.normal(2000, 500, n_samples).astype(int)
    bedrooms = np.random.randint(1, 6, n_samples)
    bathrooms = (bedrooms * 0.75 + np.random.normal(0, 0.5, n_samples)).clip(1, 4).round(1)
    age = np.random.randint(0, 50, n_samples)
    distance_to_center = np.random.uniform(1, 20, n_samples)
    
    # Target (Price) based on features with some noise
    # Base price + sqft bonus + bedroom bonus + age penalty + distance penalty
    price = (150000 + 
             sqft_living * 120 + 
             bedrooms * 25000 + 
             bathrooms * 15000 - 
             age * 2000 - 
             distance_to_center * 5000 + 
             np.random.normal(0, 20000, n_samples))
    
    df = pd.DataFrame({
        'sqft_living': sqft_living,
        'bedrooms': bedrooms,
        'bathrooms': bathrooms,
        'age': age,
        'distance_to_center': distance_to_center,
        'price': price.astype(int)
    })
    
    df.to_csv(output_path, index=False)
    print(f"Generated {n_samples} samples and saved to {output_path}")

if __name__ == "__main__":
    generate_house_data()
