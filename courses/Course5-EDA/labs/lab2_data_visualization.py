# Lab 2: Data Visualization

import pandas as pd
import matplotlib.pyplot as plt

# Sample dataset
data = {
    "Department": ["HR", "IT", "Finance", "Finance", "HR", "IT", "HR", "Finance"],
    "Salary": [50000, 60000, 75000, 80000, 55000, 65000, 48000, 72000],
    "Experience": [1, 3, 5, 6, 2, 4, 1, 5]
}

df = pd.DataFrame(data)
print("Data:\n", df)

# Histogram of salaries
plt.figure(figsize=(6,4))
plt.hist(df["Salary"], bins=5, edgecolor="black")
plt.title("Salary Distribution")
plt.xlabel("Salary")
plt.ylabel("Frequency")
plt.show()

# Boxplot of salaries by department
plt.figure(figsize=(6,4))
df.boxplot(column="Salary", by="Department", grid=False)
plt.title("Salary by Department")
plt.suptitle("")
plt.ylabel("Salary")
plt.show()

# Scatter plot: Experience vs Salary
plt.figure(figsize=(6,4))
plt.scatter(df["Experience"], df["Salary"], color="blue")
plt.title("Experience vs Salary")
plt.xlabel("Years of Experience")
plt.ylabel("Salary")
plt.show()
