# Model Notes: Member 3 (SVM and Comparative Analysis)

Notebooks: `notebooks/05_svm.ipynb`, `notebooks/06_model_comparison.ipynb`. Same frozen setup as the other models: `load_split()` (deduplicated, 4,679 train / 1,170 test), `GridSearchCV` with the shared `StratifiedKFold(5, shuffle=True, random_state=42)` on the training set only, phishing-class F1 scoring with recall recorded, and `evaluate_model()` / `save_results()` for the single test evaluation.

## Support Vector Machine

### How it works
The SVM finds the boundary that separates the classes with the largest margin; the training points closest to it (support vectors) define it. `C` trades margin width against training errors. The RBF kernel lets the boundary curve, and `gamma` sets how local each point's influence is.

### Preprocessing and tuning
- `StandardScaler` inside a `Pipeline` (the SVM is scale-sensitive; the scaler is fitted on training folds only).
- Grid: linear kernel with `C` = `[0.1, 1, 10, 100]`; RBF kernel with `C` = `[0.1, 1, 10, 100]` and `gamma` = `["scale", "auto", 0.01, 0.1]` (20 combinations).
- **Best parameters:** `kernel="rbf"`, `C=1`, `gamma=0.1`.
- **Best CV F1:** 0.9487 ± 0.0047; CV recall 0.9416. The linear kernel plateaued at about 0.923.
- ROC-AUC uses `decision_function` scores (no `probability=True`).

### Test results
- Accuracy: 0.9436; precision: 0.9529; recall: 0.9371; F1: 0.9449; ROC-AUC: 0.9773.
- Confusion matrix `[[TN, FP], [FN, TP]]`: `[[538, 28], [38, 566]]`.
- 2,228 of 4,679 training rows (48%) are support vectors, a sign of heavy class overlap near the boundary.

## Comparative analysis (summary)
- Test F1: SVM 0.9449 > Random Forest 0.9412 > Decision Tree 0.9341 > KNN 0.9333 > Naive Bayes 0.9267.
- Test recall: Decision Tree 0.9387 (37 missed) ≈ SVM 0.9371 (38 missed) > KNN = Random Forest 0.9272 > Naive Bayes 0.9106.
- Under the agreed rule (recall and F1 first), **SVM** is the best model on the test set: it is the only model in the top two on both.
- The CV robustness check (identical folds) puts Random Forest (F1 0.951) and SVM (F1 0.949) in a top tier, within one standard deviation of each other, and KNN, Decision Tree and Naive Bayes about 1.5–2 points lower. The SVM/Random Forest gap is not decisive.
- Outputs: `results/comparison_table.csv`, `results/cv_robustness.csv`, `figures/comparison/`.
