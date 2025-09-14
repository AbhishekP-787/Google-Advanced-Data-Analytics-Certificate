"""
Waze User Churn Prediction (self-contained example)
File: projects/Waze-User-Churn-Prediction/waze_churn.py
Generates a synthetic user-activity dataset, trains a churn model, evaluates and saves outputs.
"""

import os
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, confusion_matrix, roc_auc_score
import joblib

RND = 42
np.random.seed(RND)

def generate_synthetic_users(n=1200):
    regions = ["North","South","East","West"]
    days_active = np.random.poisson(8, n)  # days active last 30
    avg_session = np.round(np.random.exponential(10, n), 1)  # minutes
    reports = np.random.poisson(0.3, n)
    used_help = np.random.choice([0,1], n, p=[0.85,0.15])
    region = np.random.choice(regions, n)
    # churn probability higher if low activity and low session
    prob = 0.05 + 0.2 * (days_active < 3).astype(float) + 0.15 * (avg_session < 5).astype(float) \
           + 0.05 * (reports > 1).astype(float) - 0.02 * (used_help == 1).astype(float)
    churn = (np.random.rand(n) < prob).astype(int)
    df = pd.DataFrame({
        "user_id": np.arange(2000,2000+n),
        "days_active_30": days_active,
        "avg_session_min": avg_session,
        "reports_count": reports,
        "used_help": used_help,
        "region": region,
        "churn": churn
    })
    return df

def run():
    outdir = "projects/Waze-User-Churn-Prediction/outputs"
    os.makedirs(outdir, exist_ok=True)

    df = generate_synthetic_users(1000)
    print("Sample rows:\n", df.head(), "\n")
    print("Churn rate:", df["churn"].mean())

    # Preprocess
    X = df[["days_active_30","avg_session_min","reports_count","used_help","region"]].copy()
    X = pd.get_dummies(X, columns=["region"], drop_first=True)
    y = df["churn"]

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=RND, stratify=y)

    clf = RandomForestClassifier(n_estimators=200, random_state=RND)
    clf.fit(X_train, y_train)
    y_pred = clf.predict(X_test)
    y_proba = clf.predict_proba(X_test)[:,1]

    print("\nClassification Report:\n", classification_report(y_test, y_pred))
    print("Confusion Matrix:\n", confusion_matrix(y_test, y_pred))
    try:
        print("ROC AUC:", roc_auc_score(y_test, y_proba))
    except Exception:
        print("ROC AUC: could not compute")

    # Save model and results
    model_path = os.path.join(outdir, "waze_churn_model.joblib")
    joblib.dump(clf, model_path)
    pd.DataFrame({
        "feature": X_train.columns,
        "importance": clf.feature_importances_
    }).sort_values("importance", ascending=False).to_csv(os.path.join(outdir, "feature_importances.csv"), index=False)
    print(f"\nSaved model to: {model_path}")

    preds = X_test.copy()
    preds["y_true"] = y_test.values
    preds["y_pred"] = y_pred
    preds["y_proba"] = y_proba
    preds.to_csv(os.path.join(outdir, "test_predictions.csv"), index=False)
    print("Saved test predictions.")

if __name__ == "__main__":
    run()
