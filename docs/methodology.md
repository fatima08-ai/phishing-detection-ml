# Methodology (Frozen Experimental Setup)

| Item | Decision |
|---|---|
| Dataset | UCI Phishing Websites, ID 327 |
| Label convention | Phishing = 1 (positive class), Legitimate = 0. Raw UCI coding: -1 = phishing, 1 = legitimate |
| Duplicates | Exact duplicate rows removed before splitting (see `load_data()`) |
| Split | Stratified 80/20 train/test, `random_state=42`, indices saved in `data/processed/` |
| Cross-validation | `StratifiedKFold(n_splits=5, shuffle=True, random_state=42)` on the training set only |
| Tuning metric | F1 of the phishing class (recall also recorded) |
| Final evaluation | Test set used once per model via `src/evaluate.py` |
| Metrics | Accuracy, precision, recall, F1, ROC-AUC, confusion matrix |
| Best-model rule | Highest phishing recall and F1, with precision and ROC-AUC as supporting evidence |
| Leakage control | All preprocessing inside scikit-learn Pipelines, fitted on training data only |