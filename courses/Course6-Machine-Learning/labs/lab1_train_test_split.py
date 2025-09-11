# Lab 1: Train/Test Split and Model Training
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score

# Sample dataset: study hours vs exam score
data = {
    "Hours_Studied": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
    "Exam_Score": [35, 50, 55, 65, 70, 75, 80, 85, 90, 95]
}

df = pd.DataFrame(data)

# Define features (X) and target (y)
X = df[["Hours_Studied"]]
y = df["Exam_Score"]

# Train/Test Split (80% train, 20% test)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train Linear Regression model
model = LinearRegression()
model.fit(X_train, y_train)

# Make predictions
y_pred = model.predict(X_test)

print("Training Data:\n", X_train, "\n")
print("Test Data:\n", X_test, "\n")
print("Predictions on Test Data:\n", y_pred, "\n")

# Evaluate model
mse = mean_squared_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)

print(f"Mean Squared Error: {mse:.2f}")
print(f"R² Score: {r2:.2f}")
