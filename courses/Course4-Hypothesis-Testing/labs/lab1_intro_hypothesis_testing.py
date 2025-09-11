# Lab 1: Introduction to Hypothesis Testing

import numpy as np
from scipy import stats

# Sample data: exam scores of students
scores = np.array([85, 90, 78, 92, 88, 95, 80, 84, 91, 87])

# Population mean to test against
population_mean = 85

# Perform one-sample t-test
t_stat, p_value = stats.ttest_1samp(scores, population_mean)

print("Scores:", scores)
print("Population Mean:", population_mean)
print("T-Statistic:", t_stat)
print("P-Value:", p_value)

# Interpretation
alpha = 0.05
if p_value < alpha:
    print("Reject the null hypothesis: the sample mean is significantly different from the population mean.")
else:
    print("Fail to reject the null hypothesis: no significant difference from the population mean.")
