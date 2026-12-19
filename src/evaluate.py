"""Shared evaluation. Positive class = phishing (1). Confusion matrix = [[TN, FP], [FN, TP]]."""
import json
import pandas as pd
from sklearn.metrics import (accuracy_score, precision_score, recall_score,
                             f1_score, roc_auc_score, confusion_matrix)

from src.config import METRICS_DIR, PRED_DIR


def evaluate_model(name, model, X_test, y_test):
    y_pred = model.predict(X_test)
    y_score = (model.predict_proba(X_test)[:, 1] if hasattr(model, "predict_proba")
               else model.decision_function(X_test))
    metrics = {
        "model": name,
        "accuracy": accuracy_score(y_test, y_pred),
        "precision": precision_score(y_test, y_pred, pos_label=1),
        "recall": recall_score(y_test, y_pred, pos_label=1),
        "f1": f1_score(y_test, y_pred, pos_label=1),
        "roc_auc": roc_auc_score(y_test, y_score),
        "confusion_matrix": confusion_matrix(y_test, y_pred, labels=[0, 1]).tolist(),
    }
    return metrics, y_pred, y_score


def save_results(name, metrics, y_test, y_pred, y_score):
    METRICS_DIR.mkdir(parents=True, exist_ok=True)
    PRED_DIR.mkdir(parents=True, exist_ok=True)
    with open(METRICS_DIR / f"{name}.json", "w") as f:
        json.dump(metrics, f, indent=2)
    pd.DataFrame({"y_true": y_test.values, "y_pred": y_pred, "y_score": y_score}
                 ).to_csv(PRED_DIR / f"{name}.csv", index=False)