import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score, mean_absolute_error, mean_squared_error
from sklearn.model_selection import train_test_split
import joblib

# Set random seed for reproducibility
SEED = 42

insurance_df = pd.read_csv('medical_insurance.csv')
insurance_df = Medical_Insurance.copy() 

# Select your features and target
feature_cols = ['age', 'income', 'bmi', 'Smoker_Encoded', 'risk_score', 'chronic_count']
target_col = 'annual_medical_cost'

# Clean data - remove rows with missing values in our selected columns
model_df = insurance_df[feature_cols + [target_col]].dropna()

# Prepare features (X) and target (y)
X = model_df[feature_cols]
y = model_df[target_col]

# Split data into train and test sets
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=SEED
)

# Create and train the linear regression model
lr_model = LinearRegression()
lr_model.fit(X_train, y_train)

# Make predictions
y_pred = lr_model.predict(X_test)

# Predict & Evaluate
y1_pred = linreg.predict(X1_test)

r2 = r2_score(y_test, y1_pred)
mae = mean_absolute_error(y_test, y1_pred)

print("R²:", r2_score(y1_test, y1_pred))
print("MAE:", r2(y1_test, y1_pred)
print("RMSE:", mae)

# Save the model to a file
joblib.dump(lr_model, "linear_regression_model.pkl")
print(f"\nModel saved as 'linear_regression_model.pkl'")

joblib.dump(model_metadata, "linear_regression_full.pkl")