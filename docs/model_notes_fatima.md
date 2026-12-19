# Model Notes: Fatima (Dataset Preparation, EDA, KNN and Naive Bayes)

## Dataset preparation and EDA

- **Dataset:** UCI Phishing Websites dataset (ID 327), with 11,055 rows and 30 discrete features. Each feature has 2 or 3 observed values from `{-1, 0, 1}`.
- **Label mapping:** The source `Result` value `-1` means phishing and `1` means legitimate. `src.data.load_data()` maps these to `phishing=1` and `phishing=0`, respectively, so phishing is the positive class.
- **Duplicates:** The raw data contains 5,206 exact duplicate rows. They are dropped before splitting, leaving 5,849 unique rows.
- **Split:** The deduplicated data is split once into 4,679 training rows and 1,170 test rows using a stratified 80/20 split with `random_state=42`. The phishing proportions are 51.61% in train and 51.62% in test. Saved indices let teammates reproduce the same split.
- **EDA:** In the raw data, 6,157 sites are legitimate (55.69%) and 4,898 are phishing (44.31%). There are 22 binary features and 8 ternary features. The strongest Pearson correlations with `phishing` are `sslfinal_state` (-0.715) and `url_of_anchor` (-0.693), followed by `prefix_suffix` (-0.349) and `web_traffic` (-0.346). The most correlated feature pairs include `favicon`/`popupwindow` (0.940) and `shortining_service`/`double_slash_redirecting` (0.843).
- **Feature documentation:** Feature names in `docs/feature_descriptions.md` were aligned with the actual dataset column names.

## Shared training and evaluation setup

- Both models use the same saved stratified split. Hyperparameter selection uses only the training partition; each selected estimator is evaluated on the held-out test partition.
- Cross-validation is `StratifiedKFold(n_splits=5, shuffle=True, random_state=42)`, preserving class proportions in each fold.
- `GridSearchCV` uses phishing-class F1 (`scoring="f1"`) to balance precision and recall for the phishing class. Parallel fitting is enabled with `n_jobs=-1`.
- The pipelines keep preprocessing inside cross-validation, so encoders and scalers are fitted on each training fold rather than on validation or test data.

## K-Nearest Neighbors (KNN)

### How it works

KNN predicts a website's class from the labels of its nearest training examples. `n_neighbors` sets how many examples vote; `weights` controls whether all votes count equally or nearer examples count more; `metric` determines how distances are measured.

### Preprocessing and tuning

- A `StandardScaler` is applied in a pipeline before `KNeighborsClassifier`. Although all features use the same nominal value range, scaling standardizes their variation so features with larger variance do not dominate distance calculations. Putting the scaler in the pipeline also avoids cross-validation leakage.
- Grid: `n_neighbors` = `[3, 5, 7, 9, 11, 15]`; `weights` = `["uniform", "distance"]`; `metric` = `["euclidean", "manhattan"]` (24 combinations, evaluated with 5-fold stratified CV).
- **Best parameters:** `n_neighbors=5`, `weights="distance"`, `metric="manhattan"`.
- **Best cross-validation F1:** 0.9346.

### Test results

- Accuracy: 0.9316; precision: 0.9396; recall: 0.9272; F1: 0.9333; ROC-AUC: 0.9610.
- Confusion matrix, with rows/columns ordered legitimate then phishing: `[[530, 36], [44, 560]]`.

The distance weighting and Manhattan metric performed best on the training folds. KNN had the higher test recall and F1 of the two models, which is useful when missed phishing sites are a concern.

## Categorical Naive Bayes

### How it works

`CategoricalNB` applies Bayes' theorem to categorical feature values and assumes the features are conditionally independent given the class. Its `alpha` parameter adds smoothing so a category absent from a training fold does not produce a zero likelihood.

### Preprocessing and tuning

- `OrdinalEncoder` is configured with categories `[-1, 0, 1]` for each feature and converts them to non-negative integer codes `[0, 1, 2]`, as required by `CategoricalNB`. This treats the values as categories rather than continuous measurements.
- `CategoricalNB(min_categories=3)` reserves three categories per feature, including categories that may be absent from an individual training fold.
- Grid: `alpha` = `[0.1, 0.5, 1.0, 2.0]` (4 settings, evaluated with the same 5-fold stratified CV).
- **Best parameter:** `alpha=2.0`.
- **Best cross-validation F1:** 0.9305.

### Test results

- Accuracy: 0.9256; precision: 0.9434; recall: 0.9106; F1: 0.9267; ROC-AUC: 0.9799.
- Confusion matrix, with rows/columns ordered legitimate then phishing: `[[533, 33], [54, 550]]`.

Naive Bayes had the higher test precision and ROC-AUC, while its recall and F1 were lower than KNN's. Its conditional-independence assumption is a simplifying modeling choice; correlated features identified during EDA may limit how literally its probabilities should be interpreted.

## Saved outputs

- Tuning summaries and full cross-validation results: `results/tuning/knn_best.json`, `results/tuning/knn_cv_results.csv`, `results/tuning/naive_bayes_best.json`, and `results/tuning/naive_bayes_cv_results.csv`.
- Test metrics and predictions: `results/metrics/` and `results/predictions/`.
- Confusion-matrix figures: `figures/models/knn_confusion_matrix.png` and `figures/models/naive_bayes_confusion_matrix.png`.
