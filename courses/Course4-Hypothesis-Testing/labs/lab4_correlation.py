# Lab 4: Correlation and Linear Association

import numpy as np
from scipy import stats

# Sample data: study hours vs exam scores
study_hours = [2, 3, 4, 5, 6, 7, 8]
exam_scores = [50, 55, 60, 65, 70, 75, 80]

# Calculate Pearson correlation
corr_coef, p_val = stats.pearsonr(study_hours, exam_scores)

print("Correlation Test Results")
print(f"Pearson Correlation Coefficient: {corr_coef:.3f}")
print(f"P-value: {p_val:.3f}")

# Interpretation
alpha = 0.05
if p_val < alpha:
    print("Reject null hypothesis: There is a significant linear relationship between the variables.")
else:
    print("Fail to reject null hypothesis: No significant linear relationship found.")
