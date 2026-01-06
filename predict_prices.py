import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score

import os

# Get the directory where the script is located
script_dir = os.path.dirname(os.path.abspath(__file__))
data_path = os.path.join(script_dir, 'house_data.csv')
plot_path = os.path.join(script_dir, 'correlation_matrix.png')

# 1. Load the data
print("Loading data...")
try:
    df = pd.read_csv(data_path)
except FileNotFoundError:
    print(f"Dataset not found at {data_path}. Please run dataset_generator.py first.")
    exit()

# 2. Exploratory Data Analysis (EDA)
print("Data Preview:")
print(df.head())
print("\nDescriptive Statistics:")
print(df.describe())

# Check for correlations
plt.figure(figsize=(10, 6))
sns.heatmap(df.corr(), annot=True, cmap='coolwarm')
plt.title("Feature Correlation Matrix")
plt.savefig(plot_path)
print(f"\nCorrelation matrix saved as {plot_path}")

# 3. Preparation
X = df.drop('price', axis=1)
y = df['price']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 4. Training the Model
print("\nTraining Linear Regression model...")
model = LinearRegression()
model.fit(X_train, y_train)

# 5. Evaluation
y_pred = model.predict(X_test)
mse = mean_squared_error(y_test, y_pred)
rmse = np.sqrt(mse)
r2 = r2_score(y_test, y_pred)

print(f"\nModel Performance:")
print(f"RMSE: ${rmse:,.2f}")
print(f"R² Score: {r2:.4f}")

# 6. Prediction Example
sample_house = pd.DataFrame({
    'sqft_living': [2500],
    'bedrooms': [4],
    'bathrooms': [2.5],
    'age': [10],
    'distance_to_center': [5]
})
prediction = model.predict(sample_house)
print(f"\nPredicted price for a 2500sqft, 4-bed house: ${prediction[0]:,.2f}")
