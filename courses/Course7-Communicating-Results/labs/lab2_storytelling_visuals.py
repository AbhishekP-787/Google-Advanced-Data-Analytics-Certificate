# Course 7: Communicating Results
# Lab 2: Storytelling with Visuals

import pandas as pd
import matplotlib.pyplot as plt

# Sample data: monthly revenue for two product lines
data = {
    "Month": ["Jan", "Feb", "Mar", "Apr", "May", "Jun"],
    "Product_A": [12000, 13500, 16000, 15500, 17000, 18000],
    "Product_B": [10000, 11500, 11000, 12500, 14000, 15000]
}

df = pd.DataFrame(data)

# Plot revenue trends
plt.figure(figsize=(8,5))
plt.plot(df["Month"], df["Product_A"], marker="o", label="Product A", color="blue")
plt.plot(df["Month"], df["Product_B"], marker="s", label="Product B", color="orange")

plt.title("Monthly Revenue Trends for Product A and B")
plt.xlabel("Month")
plt.ylabel("Revenue ($)")
plt.legend()
plt.grid(True)
plt.show()

# Insight:
# Product A shows steady growth, with strong performance in May and June.
# Product B lags behind but shows improvement toward the end of the period.
