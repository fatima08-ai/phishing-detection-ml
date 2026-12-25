# Phishing Website Detection

This project compares five classical machine-learning models on the UCI Phishing Websites dataset: K-Nearest Neighbors (KNN), Naive Bayes, Decision Tree, Random Forest and Support Vector Machine (SVM). It uses pre-extracted website features for an offline experiment, not a live phishing detector.

## Dataset

The [UCI dataset](https://archive.ics.uci.edu/dataset/327/phishing+websites) contains 11,055 websites, 30 integer-valued features and a target label. The features describe URL, domain and webpage characteristics. UCI lists no missing values.

In the original data, `Result = -1` means phishing and `Result = 1` means legitimate. The project maps these to `phishing = 1` and `phishing = 0`, respectively. The raw dataset has 5,206 duplicate rows; removing them leaves 5,849 unique observations for the shared modeling split.

## Getting started

Install the requirements in a virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

In Google Colab, clone the public repository and install the same requirements:

```python
!git clone https://github.com/fatima08-ai/phishing-detection-ml.git
%cd phishing-detection-ml
!pip install -q -r requirements.txt
```

## Notebook workflow

Run the notebooks in order:

1. `00_setup_and_data_check.ipynb` downloads and checks the dataset.
2. `01_eda.ipynb` explores class balance, duplicates, feature values and correlations, and saves the EDA figures.
3. `02_preprocessing_and_split.ipynb` removes duplicates and creates the shared train/test split. Run `make_split()` once; use `load_split()` afterward to reuse the saved indices.
4. `03_knn_naive_bayes.ipynb` tunes and evaluates KNN and Categorical Naive Bayes.
5. `04_decision_tree_random_forest.ipynb` contains the Decision Tree and Random Forest experiments.
6. `05_svm.ipynb` is for the Support Vector Machine.
7. `06_model_comparison.ipynb` compares the saved results once all five models use the same split.

## How models are evaluated

The shared setup uses an 80/20 stratified split with `random_state=42`. Hyperparameters are selected with five-fold stratified cross-validation on training data only. The tuning score is F1 for the phishing class; recall is tracked because missed phishing sites matter. Each selected model is evaluated on a held-out test set using accuracy, precision, recall, F1, ROC-AUC and a confusion matrix (`[[TN, FP], [FN, TP]]`). The final comparison should prioritize phishing recall and F1, with precision and ROC-AUC as supporting measures.

Preprocessing belongs inside scikit-learn Pipelines to avoid data leakage. KNN and SVM use `StandardScaler`; Categorical Naive Bayes recodes the discrete feature values from `{-1, 0, 1}` to `{0, 1, 2}` and uses `min_categories=3`. Decision Tree and Random Forest do not require scaling.

## Results

On the shared test set, SVM achieved the highest F1 score (0.9449), while Decision Tree achieved the highest recall (0.9387). Under the project's recall-and-F1-first selection rule, SVM is the strongest overall model; the cross-validation robustness results place SVM and Random Forest close together.

## Current progress

Dataset checks, EDA, the shared deduplicated split, and results for all five models are saved in the repository. The model comparison and cross-validation robustness analysis use the shared metrics, predictions, and folds.

## Role 1 deliverables

Contributor: Fatima Jawad ([`@fatima08-ai`](https://github.com/fatima08-ai)).

- Notebooks: `notebooks/00_setup_and_data_check.ipynb`, `notebooks/01_eda.ipynb`, `notebooks/02_preprocessing_and_split.ipynb`, and `notebooks/03_knn_naive_bayes.ipynb`
- Dataset preparation and EDA: `src/data.py`, `docs/feature_descriptions.md`, and `figures/eda/`
- Shared deduplicated train/test split: `data/processed/train_idx.csv` and `data/processed/test_idx.csv`
- Model notes: `docs/model_notes_fatima.md`
- KNN and Naive Bayes metrics and test predictions: `results/metrics/knn.json`, `results/metrics/naive_bayes.json`, `results/predictions/knn.csv`, and `results/predictions/naive_bayes.csv`
- Cross-validation tuning results and figures: `results/tuning/knn_*`, `results/tuning/naive_bayes_*`, `figures/models/knn_confusion_matrix.png`, and `figures/models/naive_bayes_confusion_matrix.png`

The setup removes 5,206 duplicate rows and creates a shared 80/20 stratified split, with 4,679 training rows and 1,170 test rows. The KNN and Categorical Naive Bayes experiments use the saved split and five-fold stratified cross-validation; final models are evaluated once on the held-out test set.

## Role 2 deliverables

Contributor: Muhammad Fahad Mazhar ([`@mfm89317855-hash`](https://github.com/mfm89317855-hash)).

- Notebook: `notebooks/04_decision_tree_random_forest.ipynb`
- Model notes: `docs/model_notes_fahad.md`
- Metrics and test predictions: `results/metrics/` and `results/predictions/`
- Cross-validation tuning results and figures: `results/tuning/` and `figures/models/`

The notebook uses the shared split from `src.data.load_split()` (4,679 training rows and 1,170 test rows). Hyperparameter selection uses five-fold stratified cross-validation on the training set; each final model is evaluated on the test set once.

## Role 3 deliverables

Contributor: Zaid (Member 3).

- Notebooks: `notebooks/05_svm.ipynb` and `notebooks/06_model_comparison.ipynb`
- Model notes: `docs/model_notes_zaid.md`
- SVM metrics, predictions, and tuning results: `results/metrics/svm.json`, `results/predictions/svm.csv`, and `results/tuning/svm_*`
- Five-model comparison and cross-validation robustness results: `results/comparison_table.csv` and `results/cv_robustness.csv`
- Figures: `figures/models/` and `figures/comparison/`

The comparison notebook reads the saved metrics and predictions for all five models rather than re-entering values. The SVM scales features inside a scikit-learn pipeline, and its parameter search uses the shared training split and cross-validation folds.

## Project files

- `data/raw/` — cached UCI features and target files.
- `data/processed/` — the shared train/test row indices.
- `notebooks/` — setup, EDA, preprocessing, model training and comparison.
- `src/` — shared data-loading, configuration and evaluation functions.
- `results/metrics/` — saved evaluation metrics.
- `results/predictions/` — test labels, predictions and scores.
- `results/tuning/` — best parameters and cross-validation results.
- `figures/` — EDA and model figures.
- `docs/` — methodology, feature descriptions and model notes.

## References

- Mohammad, R. & McCluskey, L. (2012). *Phishing Websites* [Dataset]. UCI Machine Learning Repository. [https://doi.org/10.24432/C51W2X](https://doi.org/10.24432/C51W2X).
- [scikit-learn documentation](https://scikit-learn.org/stable/).
