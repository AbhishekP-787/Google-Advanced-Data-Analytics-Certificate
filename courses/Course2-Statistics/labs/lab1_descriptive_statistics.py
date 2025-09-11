# Lab 1: Descriptive Statistics
# Course 2 - Statistics

import numpy as np
import statistics as stats

# Sample dataset: exam scores
scores = [85, 90, 78, 92, 88, 95, 70, 100, 82, 87]

print("Scores:", scores)

# ---- Measures of Central Tendency ----
mean_score = np.mean(scores)
median_score = np.median(scores)
mode_score = stats.mode(scores)

print("\nMeasures of Central Tendency:")
print("Mean:", mean_score)
print("Median:", median_score)
print("Mode:", mode_score)

# ---- Measures of Spread ----
variance = np.var(scores, ddof=1)  # sample variance
std_dev = np.std(scores, ddof=1)   # sample standard deviation
minimum = np.min(scores)
maximum = np.max(scores)
score_range = maximum - minimum

print("\nMeasures of Spread:")
print("Variance:", variance)
print("Standard Deviation:", std_dev)
print("Min:", minimum)
print("Max:", maximum)
print("Range:", score_range)

# ---- Percentiles and Quartiles ----
q1 = np.percentile(scores, 25)
q2 = np.percentile(scores, 50)  # same as median
q3 = np.percentile(scores, 75)
iqr = q3 - q1

print("\nPercentiles and Quartiles:")
print("Q1 (25th percentile):", q1)
print("Q2 (50th percentile / Median):", q2)
print("Q3 (75th percentile):", q3)
print("Interquartile Range (IQR):", iqr)

# ---- Summary ----
print("\nSummary:")
print(f"Average student scored around {mean_score:.2f}, "
      f"with scores mostly ranging between {q1:.2f} and {q3:.2f}.")
