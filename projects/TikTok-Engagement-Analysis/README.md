# Project Title

**Problem**  
Concise statement of the business problem. Who is the stakeholder? Why does it matter?

**Data**  
Source, shape, key fields, and any privacy notes. Include `data/README.md` if data cannot be shared.

**Approach**  
- EDA → key patterns & visuals
- Feature engineering
- Baseline → improved models
- Validation strategy and metrics

**Results**  
- Final model performance (metrics + brief interpretation)
- Top features / insights
- Visuals in `reports/figures/`

**Business Impact**  
So-what: recommended actions, expected outcomes, or decision thresholds.

**How to Run**  
```bash
# create env & install root requirements first (see repo README)
cd projects/<this-project>
jupyter lab  # or jupyter notebook
# open notebooks in notebooks/ in order (01_*.ipynb, 02_*.ipynb, ...)
```

**Repo Structure**
```
this-project/
├─ notebooks/        # ordered notebooks (01_eda.ipynb, 02_model.ipynb, ...)
├─ src/              # reusable python modules (e.g., preprocessing.py, models.py)
├─ data/             # place raw/processed data here (excluded from git)
└─ reports/figures/  # exported plots
```
