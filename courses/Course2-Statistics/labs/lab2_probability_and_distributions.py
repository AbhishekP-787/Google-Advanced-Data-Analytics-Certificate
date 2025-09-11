# Lab 2: Probability & Distributions

import random
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Set seed for reproducibility
random.seed(42)
np.random.seed(42)

# --- Probability with a simple example ---
print("Coin Toss Simulation:\n")
outcomes = ["Heads", "Tails"]
tosses = [random.choice(outcomes) for _ in range(20)]
print("20 Tosses:", tosses)
print("Probability of Heads ~", tosses.count("Heads") / len(tosses))

# --- Random sampling ---
print("\nRandom Sampling from a Dataset:\n")
population = list(range(1, 101))  # numbers 1 to 100
sample = random.sample(population, 10)
print("Population (1–100)")
print("Sample of 10 numbers:", sample)

# --- Normal Distribution ---
print("\nNormal Distribution Example:\n")
data = np.random.normal(loc=50, scale=10, size=1000)  # mean=50, sd=10
print("Mean:", np.mean(data))
print("Standard Deviation:", np.std(data))

# Plot histogram + density curve
plt.figure(figsize=(8, 5))
sns.histplot(data, kde=True, bins=30, color="skyblue")
plt.title("Normal Distribution (mean=50, sd=10)")
plt.xlabel("Value")
plt.ylabel("Frequency")
plt.show()

# --- Sampling Distribution ---
print("\nSampling Distribution of Means:\n")
means = []
for i in range(1000):
    sample = np.random.choice(data, size=30)
    means.append(np.mean(sample))

print("Mean of sample means:", np.mean(means))
print("Standard deviation of sample means:", np.std(means))

plt.figure(figsize=(8, 5))
sns.histplot(means, kde=True, bins=30, color="lightgreen")
plt.title("Sampling Distribution of Sample Means (n=30)")
plt.xlabel("Sample Mean")
plt.ylabel("Frequency")
plt.show()
