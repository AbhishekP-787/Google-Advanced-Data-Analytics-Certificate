# Lab 3: One-Way ANOVA

import numpy as np
from scipy import stats

# Sample data: exam scores from three different teaching methods
method_A = [85, 88, 90, 93, 87]
method_B = [78, 82, 84, 80, 79]
method_C = [92, 95, 91, 89, 94]

# Perform one-way ANOVA
f_stat, p_val = stats.f_oneway(method_A, method_B, method_C)

print("One-Way ANOVA Results")
print(f"F-statistic: {f_stat:.3f}")
print(f"P-value: {p_val:.3f}")

# Interpretation
alpha = 0.05
if p_val < alpha:
    print("Reject null hypothesis: At least one group mean is significantly different.")
else:
    print("Fail to reject null hypothesis: No significant difference between group means.")
