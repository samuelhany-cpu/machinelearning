# Project 1: House Price Prediction (Regression)

Welcome to your first ML project! In this project, we are using **Linear Regression** to predict the price of a house based on its features.

## What is Regression?
Regression is a type of Supervised Learning used to predict numerical values (like prices, temperatures, or stock values).

## How to run:
1. Ensure your virtual environment is active.
2. Run the data generator:
   ```bash
   python dataset_generator.py
   ```
3. Run the prediction model:
   ```bash
   python predict_prices.py
   ```

## Learning Challenges for you:
- [ ] **Feature Engineering**: Can you create a new feature like `bed_bath_ratio`? Does it improve the model?
- [ ] **Visualization**: Try plotting `sqft_living` vs `price` using `plt.scatter`.
- [ ] **Better Models**: After you understand Linear Regression, try using `RandomForestRegressor` from `sklearn.ensemble`.
