"""
TikTok Engagement Analysis (self-contained example)
File: projects/TikTok-Engagement-Analysis/tiktok_engagement.py
Creates a synthetic video-level dataset, computes engagement metrics,
trains a small regression model to predict likes, and writes outputs.
"""

import os
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error, r2_score
from datetime import datetime

RND = 42
np.random.seed(RND)

def generate_synthetic_videos(n=300):
    topics = ["dance", "comedy", "edu", "music", "food"]
    upload_offsets = np.random.randint(0, 365, n)  # days ago
    views = np.random.poisson(lam=5000, size=n) + (np.random.rand(n) * 5000).astype(int)
    duration = np.random.randint(10, 61, n)  # seconds
    hashtags = np.random.randint(0, 8, n)
    topic = np.random.choice(topics, n, p=[0.25,0.3,0.15,0.2,0.1])
    likes = (views * (0.02 + 0.03 * (hashtags > 2))).astype(int) + (np.random.randn(n) * 100).astype(int)
    shares = (likes * 0.05).astype(int) + np.random.randint(0,10,n)
    comments = (likes * 0.03).astype(int) + np.random.randint(0,5,n)
    df = pd.DataFrame({
        "video_id": [f"vid_{i}" for i in range(n)],
        "upload_days_ago": upload_offsets,
        "views": views,
        "duration_sec": duration,
        "hashtag_count": hashtags,
        "topic": topic,
        "likes": np.clip(likes, 0, None),
        "shares": np.clip(shares, 0, None),
        "comments": np.clip(comments, 0, None)
    })
    df["engagement_rate"] = (df["likes"] + df["shares"] + df["comments"]) / (df["views"] + 1)
    return df

def run():
    outdir = "projects/TikTok-Engagement-Analysis/outputs"
    os.makedirs(outdir, exist_ok=True)

    df = generate_synthetic_videos(350)
    print("Sample:\n", df.head(), "\n")
    print("Top 5 videos by engagement rate:\n", df.sort_values("engagement_rate", ascending=False).head())

    # Save a CSV of top performers
    top_csv = os.path.join(outdir, "top_videos.csv")
    df.sort_values("engagement_rate", ascending=False).head(20).to_csv(top_csv, index=False)
    print(f"\nSaved top performers to: {top_csv}")

    # --- Predict likes from features ---
    X = df[["views","duration_sec","hashtag_count","upload_days_ago"]].copy()
    X = pd.get_dummies(pd.concat([X, pd.get_dummies(df["topic"], prefix="topic")], axis=1))
    y = df["likes"]

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=RND)

    model = RandomForestRegressor(n_estimators=150, random_state=RND)
    model.fit(X_train, y_train)

    y_pred = model.predict(X_test)
    print("\nRegression performance:")
    print("MSE:", mean_squared_error(y_test, y_pred))
    print("R2:", r2_score(y_test, y_pred))

    # Feature importances
    fi = pd.DataFrame({"feature": X_train.columns, "importance": model.feature_importances_}).sort_values("importance", ascending=False)
    fi_path = os.path.join(outdir, "feature_importances.csv")
    fi.to_csv(fi_path, index=False)
    print(f"Saved feature importances to: {fi_path}")

    # Save predictions
    preds = X_test.copy()
    preds["likes_true"] = y_test.values
    preds["likes_pred"] = y_pred
    preds_path = os.path.join(outdir, "regression_predictions.csv")
    preds.to_csv(preds_path, index=False)
    print(f"Saved regression predictions to: {preds_path}")

if __name__ == "__main__":
    run()
