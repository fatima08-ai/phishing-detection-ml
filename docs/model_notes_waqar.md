# Model Notes: Waqar (Decision Tree and Random Forest)

Notebook: `notebooks/04_decision_tree_random_forest.ipynb`. Uses `load_split()` (deduplicated data, 4,679 train / 1,170 test), `GridSearchCV` with the shared `StratifiedKFold(5, shuffle=True, random_state=42)` on the training set only, scoring phishing-class F1 with recall recorded, and `evaluate_model()` / `save_results()` for the single test evaluation.

## Decision Tree

### How it works
The tree repeatedly splits the data on the feature and threshold that make the resulting groups purest (Gini impurity or entropy). Each leaf predicts the majority class of the training rows that reach it. A fully grown tree memorises the training data, so depth and leaf-size limits act as regularisation.

### Preprocessing and tuning
- No preprocessing: splits are threshold-based, so scaling changes nothing, and the `{-1, 0, 1}` codes are already ordered.
- Grid: `criterion` = `["gini", "entropy"]`; `max_depth` = `[None, 5, 10, 15, 20, 25]`; `min_samples_split` = `[2, 5, 10]`; `min_samples_leaf` = `[1, 2, 4]` (108 combinations).
- Overfitting check: an unrestricted tree reached depth 22 with 420 leaves, train F1 0.994 vs CV F1 0.922.
- **Best parameters:** `criterion="entropy"`, `max_depth=10`, `min_samples_split=2`, `min_samples_leaf=1` (115 leaves).
- **Best CV F1:** 0.9348 ± 0.0032; CV recall 0.9267.

### Test results
- Accuracy: 0.9316; precision: 0.9295; recall: 0.9387; F1: 0.9341; ROC-AUC: 0.9812.
- Confusion matrix `[[TN, FP], [FN, TP]]`: `[[523, 43], [37, 567]]`.

## Random Forest

### How it works
The forest trains many trees, each on a bootstrap sample of the training rows and each considering only a random subset of features at every split. It predicts by averaging the trees' probabilities. Because the trees' errors are only partly correlated, averaging reduces the variance of a single deep tree (bagging).

### Preprocessing and tuning
- No preprocessing, for the same reasons as the Decision Tree.
- Grid: `n_estimators` = `[100, 200, 300]`; `max_depth` = `[None, 10, 20]`; `min_samples_leaf` = `[1, 2, 4]`; `max_features` = `["sqrt", "log2"]` (54 combinations).
- An out-of-bag error curve showed little gain beyond 100–200 trees.
- **Best parameters:** `n_estimators=300`, `max_features="log2"`, `max_depth=None`, `min_samples_leaf=1`.
- **Best CV F1:** 0.9509 ± 0.0052; CV recall 0.9462.

### Test results
- Accuracy: 0.9402; precision: 0.9556; recall: 0.9272; F1: 0.9412; ROC-AUC: 0.9857.
- Confusion matrix `[[TN, FP], [FN, TP]]`: `[[540, 26], [44, 560]]`.

## Interpretation
- The forest has higher test F1, accuracy, precision and ROC-AUC, and higher CV F1 and CV recall.
- On this test split the tree has higher recall (37 vs 44 missed phishing sites), while the forest has fewer false alarms (26 vs 43). A 7-site gap is within CV variation, so it is not decisive.
- Both models rely most on `sslfinal_state` and `url_of_anchor`. Impurity importance shows what the models used, not causal facts about phishing, and it can shift credit between correlated features.

## Saved outputs
- Metrics and predictions: `results/metrics/{decision_tree,random_forest}.json`, `results/predictions/{decision_tree,random_forest}.csv`.
- Tuning: `results/tuning/{decision_tree,random_forest}_best.json`, `*_cv_results.csv`, `dt_rf_feature_importance.csv`.
- Figures: `figures/models/` (confusion matrices, ROC curves, tree structure, feature importance, depth curve, OOB curve).
