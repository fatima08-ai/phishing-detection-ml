# Phishing Website Detection: Comparison of Five Classical ML Algorithms

Comparative evaluation of KNN, Naive Bayes, Decision Tree, Random Forest and SVM on the
[UCI Phishing Websites dataset](https://archive.ics.uci.edu/dataset/327/phishing+websites) (ID 327).

## Setup
Install the requirements with `pip install -r requirements.txt`. In Google Colab, start each notebook with:

    !git clone https://github.com/fatima08-ai/phishing-detection-ml.git
    %cd phishing-detection-ml
    !pip install -q -r requirements.txt

## Structure
- `notebooks/`: 00 setup, 01 EDA, 02 preprocessing and split, 03 KNN and Naive Bayes, 04 Decision Tree and Random Forest, 05 SVM, 06 comparison
- `src/`: shared code (`config.py`, `data.py`, `evaluate.py`)
- `results/`: metrics, predictions and tuning output, one file per model
- `docs/`: methodology, feature descriptions, model notes

## Team roles
- Member 1: dataset preparation, EDA, KNN, Naive Bayes
- Member 2: Decision Tree, Random Forest
- Member 3: SVM, comparative analysis

## Citation
Dataset: UCI Machine Learning Repository, Phishing Websites (ID 327).