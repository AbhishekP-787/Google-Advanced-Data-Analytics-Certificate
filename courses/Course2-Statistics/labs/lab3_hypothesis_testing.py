# Lab 3: Hypothesis Testing

import numpy as np
from scipy import stats

# Sample data: exam scores for two groups (e.g., control vs. experimental)
group_a = [85, 90, 88, 75, 95, 80, 85, 92, 78, 88]
group_b = [82, 85, 84, 70, 90, 76, 80, 87, 74, 83]

print("Group A Scores:", group_a)
print("Group B Scores:", group_b)

# Step 1: Calculate means
mean_a = np.mean(group_a)
mean_b = np.mean(group_b)

print(f"\nMean of Group A: {mean_a:.2f}")
print(f"Mean of Group B: {mean_b:.2f}")

# Step 2: Perform two-sample t-test
t_stat, p_value = stats.ttest_ind(group_a, group_b)

print(f"\nT-Statistic: {t_stat:.4f}")
print(f"P-Value: {p_value:.4f}")

# Step 3: Interpret results
alpha = 0.05
if p_value < alpha:
    print("\nConclusion: Reject the null hypothesis. There is a significant difference between Group A and Group B.")
else:
    print("\nConclusion: Fail to reject the null hypothesis. No significant difference found between Group A and Group B.")
