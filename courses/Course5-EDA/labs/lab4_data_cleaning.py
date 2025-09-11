# Lab 4: Data Cleaning in EDA
# Course 5 - Exploratory Data Analysis (EDA)

import pandas as pd
import numpy as np

# Sample dataset with missing values and duplicates
data = {
    "Name": ["Alice", "Bob", "Charlie", "David", "Alice", "Eve"],
    "Age": [25, np.nan, 30, 45, 25, 28],
    "Salary": [50000, 60000, np.nan, 80000, 50000, 70000],
    "Department": ["HR", "IT", "Finance", "IT", "HR", None]
}

df = pd.DataFrame(data)
print("Original DataFrame:\n", df)

# Handling missing values
df["Age"].fillna(df["Age"].mean(), inplace=True)
df["Salary"].fillna(df["Salary"].median(), inplace=True)
df["Department"].fillna("Unknown", inplace=True)

print("\nAfter Handling Missing Values:\n", df)

# Removing duplicates
df = df.drop_duplicates()
print("\nAfter Removing Duplicates:\n", df)

# Renaming columns
df.rename(columns={"Salary": "Annual_Salary"}, inplace=True)
print("\nAfter Renaming Columns:\n", df)

# Changing data type
df["Age"] = df["Age"].astype(int)
print("\nFinal Cleaned DataFrame:\n", df)
