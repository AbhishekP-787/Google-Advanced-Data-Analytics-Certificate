# Lab 3: Decision Trees

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier, export_text
from sklearn.metrics import accuracy_score

# Sample dataset: Hours studied & attendance vs pass/fail
data = {
    "Hours_Studied": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
    "Attendance": [60, 65, 70, 75, 80, 85, 90, 95, 96, 98],
    "Passed": [0, 0, 0, 0, 1, 1, 1, 1, 1, 1]  # 0 = Fail, 1 = Pass
}

df = pd.DataFrame(data)

# Features (X) and Target (y)
X = df[["Hours_Studied", "Attendance"]]
y = df["Passed"]

# Train/Test Split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)

# Train Decision Tree
clf = DecisionTreeClassifier(max_depth=3, random_state=42)
clf.fit(X_train, y_train)

# Predictions
y_pred = clf.predict(X_test)

print("Test Data:\n", X_test, "\n")
print("Predictions:\n", y_pred, "\n")

# Accuracy
print("Accuracy:", accuracy_score(y_test, y_pred))

# Display tree rules
print("\nDecision Tree Rules:\n")
print(export_text(clf, feature_names=list(X.columns)))
