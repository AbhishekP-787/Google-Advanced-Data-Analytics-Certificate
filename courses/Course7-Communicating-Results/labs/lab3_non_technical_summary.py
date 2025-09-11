# Course 7: Communicating Results
# Lab 3: Communicating Insights with a Non-Technical Audience

# Instead of heavy code, this lab emphasizes writing clear summaries
# that explain results in plain language.

# Example scenario:
# A company tested two marketing campaigns (A and B).
# Campaign A brought in 12% more new customers than Campaign B.

# Technical result:
# - p-value = 0.02 (< 0.05), meaning the difference is statistically significant.

# Non-technical summary:
summary = """
The analysis shows that Campaign A was more effective than Campaign B,
bringing in 12% more new customers. This difference is unlikely to be
due to chance, so we recommend prioritizing Campaign A for future efforts.
"""

print(summary)
