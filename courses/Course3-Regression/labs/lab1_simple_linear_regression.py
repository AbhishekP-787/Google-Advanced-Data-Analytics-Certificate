# lab1_simple_linear_regression.py

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression

# Sample dataset
data = {
    "YearsExperience": [1, 2, 3, 4, 5, 6, 7],
    "Salary": [30000, 35000, 40000, 50000, 60000, 65000, 70000]
}

df = pd.DataFrame(data)
print("Dataset:\n", df)

# Split into features and target
X = df[["YearsExperience"]]
y = df["Salary"]

# Train model
model = LinearRegression()
model.fit(X, y)

# Predictions
df["PredictedSalary"] = model.predict(X)
print("\nPredictions:\n", df)

# Model coefficients
print("\nIntercept:", model.intercept_)
print("Slope:", model.coef_[0])

# Visualization
plt.scatter(X, y, color="blue", label="Actual")
plt.plot(X, df["PredictedSalary"], color="red", label="Regression Line")
plt.xlabel("Years of Experience")
plt.ylabel("Salary")
plt.legend()
plt.title("Simple Linear Regression: Experience vs Salary")
plt.show()