"""
HR Analytics Capstone (self-contained example)
File: projects/HR-Analytics-Capstone/hr_capstone.py
Generates a synthetic HR dataset, does EDA, trains a classifier to predict Attrition,
evaluates it, and writes some outputs (model + feature importances + sample CSV).
"""

import os
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, confusion_matrix, roc_auc_score
import joblib
from datetime import datetime

RND = 42
np.random.seed(RND)

def generate_synthetic_hr(n=500):
    depts = ["Sales", "HR", "IT", "Finance", "Marketing"]
    data = {
        "EmployeeID": np.arange(1000, 1000 + n),
        "Age": np.random.randint(21, 60, n),
        "Department": np.random.choice(depts, n, p=[0.25,0.15,0.25,0.2,0.15]),
        "Salary": np.round(np.random.normal(60000, 15000, n)).astype(int),
        "TenureYears": np.round(np.abs(np.random.normal(3.5, 2.5, n)), 1),
        "JobSatisfaction": np.random.randint(1, 6, n),
        "OverTime": np.random.choice(["Yes","No"], n, p=[0.3, 0.7]),
    }
    df = pd.DataFrame(data)

    # Create a synthetic Attrition label with some correlation:
    # Higher attrition probability for low satisfaction, overtime, low tenure, low salary
    base_prob = 0.08
    prob = (base_prob
            + 0.10 * (df["JobSatisfaction"] <= 2).astype(float)
            + 0.08 * (df["OverTime"] == "Yes").astype(float)
            + 0.06 * (df["TenureYears"] < 2).astype(float)
            + 0.04 * ((df["Salary"] < df["Salary"].median()).astype(float))
           )
    df["Attrition"] = np.random.rand(n) < prob
    df["Attrition"] = df["Attrition"].map({True: "Yes", False: "No"})
    return df

def run():
    outdir = "projects/HR-Analytics-Capstone/outputs"
    os.makedirs(outdir, exist_ok=True)

    # --- Data ---
    df = generate_synthetic_hr(600)
    print("Sample rows:\n", df.head(), "\n")
    print("Attrition distribution:\n", df["Attrition"].value_counts(normalize=True))

    # Save sample CSV
    sample_csv = os.path.join(outdir, f"hr_sample_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv")
    df.sample(10, random_state=RND).to_csv(sample_csv, index=False)
    print(f"\nSaved sample preview CSV to: {sample_csv}")

    # --- Preprocessing ---
    X = df[["Age","Salary","TenureYears","JobSatisfaction","OverTime","Department"]].copy()
    y = (df["Attrition"] == "Yes").astype(int)

    # One-hot encode categorical
    X = pd.get_dummies(X, columns=["OverTime","Department"], drop_first=True)

    # Train/test split
    X_train, X_test, y_train, y_test = train_test_split(X, y,
                                                        test_size=0.25,
                                                        random_state=RND,
                                                        stratify=y)
    # --- Model ---
    clf = RandomForestClassifier(n_estimators=200, random_state=RND)
    clf.fit(X_train, y_train)

    y_pred = clf.predict(X_test)
    y_proba = clf.predict_proba(X_test)[:, 1]

    # --- Evaluation ---
    print("\nClassification Report:\n", classification_report(y_test, y_pred))
    print("Confusion Matrix:\n", confusion_matrix(y_test, y_pred))
    try:
        roc = roc_auc_score(y_test, y_proba)
        print(f"ROC AUC: {roc:.3f}")
    except Exception:
        print("ROC AUC: could not compute")

    # --- Save model and artifacts ---
    model_path = os.path.join(outdir, "hr_attrition_model.joblib")
    joblib.dump(clf, model_path)
    print(f"\nSaved model to: {model_path}")

    feat_imp = pd.DataFrame({
        "feature": X_train.columns,
        "importance": clf.feature_importances_
    }).sort_values("importance", ascending=False)
    fi_path = os.path.join(outdir, "feature_importances.csv")
    feat_imp.to_csv(fi_path, index=False)
    print(f"Saved feature importances to: {fi_path}")

    # Save test predictions
    preds = X_test.copy()
    preds["y_true"] = y_test.values
    preds["y_pred"] = y_pred
    preds["y_proba"] = y_proba
    preds_path = os.path.join(outdir, "test_predictions.csv")
    preds.to_csv(preds_path, index=False)
    print(f"Saved test predictions to: {preds_path}")

if __name__ == "__main__":
    run()
