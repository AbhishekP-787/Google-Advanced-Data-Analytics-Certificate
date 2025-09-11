# Course 7: Communicating Results

import pandas as pd
import matplotlib.pyplot as plt

# Sample data: employee attrition by department
data = {
    "Department": ["Sales", "HR", "IT", "Finance"],
    "Employees": [50, 30, 40, 35],
    "Attrition": [10, 5, 7, 4]
}

df = pd.DataFrame(data)

# Bar chart of employees per department
plt.figure(figsize=(6,4))
plt.bar(df["Department"], df["Employees"], color="skyblue")
plt.title("Number of Employees per Department")
plt.xlabel("Department")
plt.ylabel("Employees")
plt.show()

# Attrition rate
df["AttritionRate"] = df["Attrition"] / df["Employees"]

# Attrition rate by department
plt.figure(figsize=(6,4))
plt.bar(df["Department"], df["AttritionRate"], color="salmon")
plt.title("Attrition Rate per Department")
plt.xlabel("Department")
plt.ylabel("Attrition Rate")
plt.show()
