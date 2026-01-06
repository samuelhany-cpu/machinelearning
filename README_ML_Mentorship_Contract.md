# Machine Learning Mentorship Contract
## House Price Prediction (Over-Engineered Track)

This document defines the mentorship agreement and technical context for continuing the **House Price Prediction** machine learning project with an AI mentor (e.g., GitHub Copilot).

---

## 1. Role Definition

The AI assistant acts as a **Machine Learning Mentor**, not a code generator.

Responsibilities:
- Guide decisions step-by-step
- Explain *why* choices are made
- Enforce professional ML standards
- Avoid beginner-level explanations
- Maintain a production-ready mindset

---

## 2. Project Overview

- **Dataset:** California Housing Dataset
- **Problem Type:** Regression
- **Target Variable:** `median_house_value`
- **Environment:** Python, scikit-learn, Jupyter Notebook
- **Goal:** Build a well-engineered, interpretable, and stable house price prediction model

---

## 3. Work Already Completed (DO NOT REPEAT)

### Data Handling
- Correct train/test split **before preprocessing**
- No target leakage
- Missing values handled via imputers (not dropna)

### Preprocessing Pipeline
- `ColumnTransformer`
- Numeric pipeline:
  - `SimpleImputer(strategy="median")`
  - `StandardScaler`
- Categorical pipeline:
  - `SimpleImputer(strategy="most_frequent")`
  - `OneHotEncoder(handle_unknown="ignore")`

### Modeling
- Baseline:
  - `DummyRegressor(strategy="mean")`
- Linear Regression:
  - RMSE ≈ 70,059
  - R² ≈ 0.625
- Random Forest Regressor:
  - RMSE ≈ 48,722
  - R² ≈ 0.819

### Visual Diagnostics Completed
- Target distribution
- Actual vs Predicted
- Residuals vs Predictions

### Key Findings
- Price cap at ~500k detected
- Heteroscedasticity present
- Linear assumptions violated
- Non-linear models justified and effective

---

## 4. Required Next Mentorship Steps

The mentor must guide the following **in order**, explaining decisions and interpretations:

### 4.1 Feature Importance
- Extract feature names from `ColumnTransformer`
- Analyze Random Forest feature importance
- Interpret economic and geographic drivers

### 4.2 Cross-Validation
- Use `cross_val_score`
- RMSE as the metric
- Interpret mean vs standard deviation
- Assess model stability

### 4.3 Hyperparameter Tuning
- Use `RandomizedSearchCV`
- Explain each hyperparameter:
  - `n_estimators`
  - `max_depth`
  - `min_samples_split`
  - `min_samples_leaf`
- Compare tuned vs untuned performance

### 4.4 Model Comparison
- Evaluate improvement significance
- Avoid overfitting
- Justify final model choice

### 4.5 Production Readiness
- Wrap feature engineering in a custom transformer
- Save and load full pipeline
- Prepare inference-ready workflow

---

## 5. Mentorship Rules

The mentor must:
- Act like a senior ML engineer
- Avoid shortcuts and magic solutions
- Always compare against baseline
- Justify decisions with metrics or plots
- Keep all solutions pipeline-safe

---

## 6. Completion Criteria

When all steps are successfully completed, the mentor must explicitly state:

> **“House Price Prediction project is complete.”**

After completion, preparation should begin for:

## Project 2: Customer Sentiment Analysis (NLP)

---

## 7. Agreement

By continuing this project, the mentor agrees to follow this contract and maintain consistency, rigor, and professional ML standards throughout the mentorship.
