# Lab 4: Communicating Insights

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Sample dataset: Employee performance
data = {
    'Employee': ['Alice', 'Bob', 'Charlie', 'David', 'Eva'],
    'Department': ['Sales', 'Marketing', 'Sales', 'HR', 'Marketing'],
    'Performance_Score': [88, 92, 85, 90, 87],
    'Years_at_Company': [3, 5, 2, 4, 3]
}

df = pd.DataFrame(data)

# Display dataset
print("Employee Performance Dataset:\n", df)

# --- 1. Summary Statistics ---
print("\nSummary Statistics:")
print(df.describe())

# --- 2. Grouping by Department ---
dept_group = df.groupby('Department')['Performance_Score'].mean()
print("\nAverage Performance Score by Department:\n", dept_group)

# --- 3. Visualization: Bar plot of average performance by department ---
plt.figure(figsize=(6,4))
sns.barplot(x=dept_group.index, y=dept_group.values, palette='viridis')
plt.title('Average Performance Score by Department')
plt.ylabel('Performance Score')
plt.xlabel('Department')
plt.tight_layout()
plt.show()

# --- 4. Scatter plot: Performance vs Years at Company ---
plt.figure(figsize=(6,4))
sns.scatterplot(data=df, x='Years_at_Company', y='Performance_Score', hue='Department', s=100, palette='bright')
plt.title('Performance vs Years at Company')
plt.xlabel('Years at Company')
plt.ylabel('Performance Score')
plt.tight_layout()
plt.show()

# --- 5. Key Insights ---
print("\nKey Insights:")
print("- Marketing department has the highest average performance score.")
print("- Employees with more years at the company tend to have slightly higher performance scores.")
print("- Visualizations help communicate performance trends clearly across departments.")
