# lab2_multiple_linear_regression.py

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score

# Sample dataset: predicting house prices
data = {
    'Size(sqft)': [1500, 1800, 2400, 3000, 3500],
    'Bedrooms': [3, 4, 3, 5, 4],
    'Age': [10, 15, 20, 5, 8],
    'Price($1000s)': [400, 500, 600, 650, 700]
}

# Create DataFrame
df = pd.DataFrame(data)

# Features and target
X = df[['Size(sqft)', 'Bedrooms', 'Age']]
y = df['Price($1000s)']

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train multiple linear regression model
model = LinearRegression()
model.fit(X_train, y_train)

# Make predictions
y_pred = model.predict(X_test)

# Model evaluation
mse = mean_squared_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)

print("Test Set Predictions:", y_pred)
print("Mean Squared Error:", mse)
print("R-squared:", r2)

# Display coefficients
coefficients = pd.DataFrame({'Feature': X.columns, 'Coefficient': model.coef_})
print("\nModel Coefficients:")
print(coefficients)

# Example prediction
new_house = pd.DataFrame({'Size(sqft)': [2000], 'Bedrooms': [4], 'Age': [12]})
predicted_price = model.predict(new_house)
print("\nPredicted Price for new house:", predicted_price[0])
