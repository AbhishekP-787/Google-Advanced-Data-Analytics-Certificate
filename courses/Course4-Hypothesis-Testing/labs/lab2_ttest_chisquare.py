import numpy as np
from scipy import stats

# Sample data for two groups
group1 = [22, 25, 19, 24, 30, 28, 23]
group2 = [32, 30, 35, 28, 33, 31, 29]

# Independent two-sample t-test
t_stat, p_val = stats.ttest_ind(group1, group2)
print(f"T-test statistic: {t_stat:.3f}")
print(f"P-value: {p_val:.3f}")

# Interpretation
alpha = 0.05
if p_val < alpha:
    print("Reject null hypothesis: The groups are significantly different")
else:
    print("Fail to reject null hypothesis: No significant difference between groups")

# Chi-square test for categorical data
observed = np.array([[20, 15], [30, 35]])
chi2, p_chi, dof, expected = stats.chi2_contingency(observed)

print(f"\nChi-square statistic: {chi2:.3f}")
print(f"P-value: {p_chi:.3f}")
print(f"Degrees of freedom: {dof}")
print("Expected frequencies:\n", expected)

if p_chi < alpha:
    print("Reject null hypothesis: The categorical variables are dependent")
else:
    print("Fail to reject null hypothesis: Variables are independent")
