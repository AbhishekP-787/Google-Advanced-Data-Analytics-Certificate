# Lab 3: Correlation & Feature Relationships

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Sample dataset
data = {
    "Salary": [50000, 60000, 75000, 80000, 55000, 65000, 48000, 72000],
    "Experience": [1, 3, 5, 6, 2, 4, 1, 5],
    "Performance_Score": [3, 4, 5, 5, 3, 4, 2, 5]
}

df = pd.DataFrame(data)
print("Dataset:\n", df)

# Compute correlation matrix
corr_matrix = df.corr()
print("\nCorrelation Matrix:\n", corr_matrix)

# Heatmap visualization
plt.figure(figsize=(6, 4))
sns.heatmap(corr_matrix, annot=True, cmap="coolwarm", fmt=".2f")
plt.title("Correlation Heatmap")
plt.show()

# Pairplot for relationships
sns.pairplot(df)
plt.show()
