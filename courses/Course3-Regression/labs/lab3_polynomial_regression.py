# lab3_polynomial_regression.py

import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import PolynomialFeatures
from sklearn.metrics import mean_squared_error, r2_score

# Sample data: Hours studied vs Score
hours = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10]).reshape(-1, 1)
scores = np.array([50, 55, 65, 70, 72, 75, 78, 85, 88, 90])

# Transform features to polynomial (degree 2)
poly = PolynomialFeatures(degree=2)
hours_poly = poly.fit_transform(hours)

# Fit Linear Regression on polynomial features
model = LinearRegression()
model.fit(hours_poly, scores)

# Predict scores
scores_pred = model.predict(hours_poly)

# Model evaluation
mse = mean_squared_error(scores, scores_pred)
r2 = r2_score(scores, scores_pred)

print(f"Predicted Scores: {scores_pred}")
print(f"Mean Squared Error: {mse:.2f}")
print(f"R^2 Score: {r2:.2f}")

# Plotting
plt.scatter(hours, scores, color='blue', label='Actual Scores')
plt.plot(hours, scores_pred, color='red', label='Polynomial Fit')
plt.xlabel("Hours Studied")
plt.ylabel("Score")
plt.title("Polynomial Regression: Hours vs Score")
plt.legend()
plt.show()
