# Google Advanced Data Analytics Certificate — Portfolio & Labs

A consolidated, **code-first** archive of my work across the Google Advanced Data Analytics Professional Certificate (Courses 1–8), plus **polished portfolio projects**. This repo is designed for recruiters, collaborators, and peers to review my data science workflow end-to-end — from basic Python/statistics to machine learning and a capstone project.

## 🔎 What’s inside

- **/courses/** — Clean lab solutions only (no MCQs). Each lab includes objectives, datasets, and step-by-step code with explanations.
- **/projects/** — Polished, recruiter-facing projects:
  - `Waze-User-Churn-Prediction` — Classification to predict churn and retention insights.
  - `TikTok-Engagement-Analysis` — Content performance & engagement modeling.
  - `HR-Analytics-Capstone` — Attrition analysis & predictive modeling with business recommendations.
- **/templates/** — Reusable README templates for labs and projects.
- **/scripts/** — Small utilities (environment setup, etc.).

> **Note:** Proprietary Coursera content (e.g., MCQs or full datasets) is not included. Where necessary, I provide synthetic samples or clear instructions to obtain data.

## 🧭 Repo Map

```
Google-Advanced-Data-Analytics-Certificate/
├─ courses/
│  ├─ Course1-Foundations/
│  │  ├─ labs/
│  │  └─ README.md
│  ├─ Course2-Statistics/
│  │  ├─ labs/
│  │  └─ README.md
│  ├─ Course3-Regression/
│  │  ├─ labs/
│  │  └─ README.md
│  ├─ Course4-Hypothesis-Testing/
│  │  ├─ labs/
│  │  └─ README.md
│  ├─ Course5-EDA/
│  │  ├─ labs/
│  │  └─ README.md
│  ├─ Course6-Machine-Learning/
│  │  ├─ labs/
│  │  └─ README.md
│  ├─ Course7-Communicating-Results/
│  │  ├─ labs/
│  │  └─ README.md
│  └─ Course8-Job-Search-with-AI/
│     ├─ labs/
│     └─ README.md
├─ projects/
│  ├─ Waze-User-Churn-Prediction/
│  │  ├─ notebooks/  ├─ src/  ├─ data/  └─ reports/figures/
│  ├─ TikTok-Engagement-Analysis/
│  │  ├─ notebooks/  ├─ src/  ├─ data/  └─ reports/figures/
│  └─ HR-Analytics-Capstone/
│     ├─ notebooks/  ├─ src/  ├─ data/  └─ reports/figures/
├─ templates/
│  ├─ LAB_README_TEMPLATE.md
│  └─ PROJECT_README_TEMPLATE.md
├─ scripts/
│  ├─ setup.sh
│  └─ Makefile
├─ .gitignore
├─ requirements.txt
└─ README.md
```

## 🚀 Quickstart

```bash
# 1) Clone and enter
git clone https://github.com/<your-username>/Google-Advanced-Data-Analytics-Certificate.git
cd Google-Advanced-Data-Analytics-Certificate

# 2) Create environment (Python 3.10+ recommended)
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate

# 3) Install dependencies
pip install -r requirements.txt

# 4) (Optional) Register kernel for Jupyter
python -m ipykernel install --user --name ada-venv
```

## 🧪 Reproducibility & Data

- Each lab/project includes a **How to Run** section with exact steps.
- Datasets: where course data is not redistributable, I include either `sample_*.csv` or instructions to download from the original source and place under `data/`.
- Random seeds are fixed where applicable for consistent results.

## ✨ Featured Projects

- [`projects/Waze-User-Churn-Prediction`](projects/Waze-User-Churn-Prediction/README.md)
- [`projects/TikTok-Engagement-Analysis`](projects/TikTok-Engagement-Analysis/README.md)
- [`projects/HR-Analytics-Capstone`](projects/HR-Analytics-Capstone/README.md)

## 🧩 Tech Stack

Python, Pandas, NumPy, Scikit-learn, XGBoost, Matplotlib/Seaborn, Statsmodels, SciPy, Plotly, Jupyter.

## 📄 License

This repository contains my original work. Educational datasets and references belong to their respective owners and may be subject to additional terms.
