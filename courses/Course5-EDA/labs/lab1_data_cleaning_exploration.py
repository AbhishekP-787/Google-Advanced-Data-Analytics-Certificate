# Lab 1: Data Cleaning and Exploration

import pandas as pd
import numpy as np

# Sample dataset
data = {
    "Name": ["Alice", "Bob", "Charlie", "David", "Eva", "Frank", None],
    "Age": [25, 30, 35, None, 29, 40, 22],
    "Department": ["HR", "IT", "Finance", "Finance", None, "IT", "HR"],
    "Salary": [50000, 60000, 75000, 80000, 55000, None, 45000]
}

df = pd.DataFrame(data)
print("Original DataFrame:\n", df)

# Handling missing values
df["Age"].fillna(df["Age"].mean(), inplace=True)
df["Department"].fillna("Unknown", inplace=True)
df["Salary"].fillna(df["Salary"].median(), inplace=True)
df["Name"].fillna("Unknown", inplace=True)

print("\nDataFrame after handling missing values:\n", df)

# Summary statistics
print("\nSummary Statistics:\n", df.describe(include="all"))

# Group by Department
dept_summary = df.groupby("Department")["Salary"].mean()
print("\nAverage Salary by Department:\n", dept_summary)

# Detecting outliers (simple rule: salary > mean + 2*std)
mean_salary = df["Salary"].mean()
std_salary = df["Salary"].std()
outliers = df[df["Salary"] > mean_salary + 2*std_salary]

print("\nOutliers in Salary:\n", outliers)
