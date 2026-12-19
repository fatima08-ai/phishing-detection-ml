"""Data loading and split utilities. Label convention: phishing = 1, legitimate = 0."""
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split

from src.config import RANDOM_STATE, TEST_SIZE, RAW_DIR, SPLIT_DIR


def _load_raw():
    """Raw UCI features and target. Cached in data/raw/ after the first download."""
    f_path, t_path = RAW_DIR / "features.csv", RAW_DIR / "target.csv"
    if f_path.exists() and t_path.exists():
        return pd.read_csv(f_path), pd.read_csv(t_path)
    from ucimlrepo import fetch_ucirepo
    ds = fetch_ucirepo(id=327)
    X, y = ds.data.features.copy(), ds.data.targets.copy()
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    X.to_csv(f_path, index=False)
    y.to_csv(t_path, index=False)
    return X, y


def load_data(drop_duplicates=True):
    """Return X, y with y converted to phishing=1 / legitimate=0 (raw UCI: -1 = phishing)."""
    X, y_raw = _load_raw()
    y = (y_raw.iloc[:, 0] == -1).astype(int)
    y.name = "phishing"
    if drop_duplicates:
        df = X.copy()
        df["phishing"] = y
        df = df.drop_duplicates().reset_index(drop=True)
        X, y = df.drop(columns="phishing"), df["phishing"]
    return X, y


def make_split():
    """Run ONCE (Member 1). Saves row indices of the stratified train/test split."""
    X, y = load_data()
    idx = np.arange(len(X))
    train_idx, test_idx = train_test_split(
        idx, test_size=TEST_SIZE, stratify=y, random_state=RANDOM_STATE)
    SPLIT_DIR.mkdir(parents=True, exist_ok=True)
    pd.Series(train_idx).to_csv(SPLIT_DIR / "train_idx.csv", index=False, header=False)
    pd.Series(test_idx).to_csv(SPLIT_DIR / "test_idx.csv", index=False, header=False)


def load_split():
    """Return X_train, X_test, y_train, y_test from the saved indices."""
    X, y = load_data()
    tr = pd.read_csv(SPLIT_DIR / "train_idx.csv", header=None)[0].values
    te = pd.read_csv(SPLIT_DIR / "test_idx.csv", header=None)[0].values
    return X.iloc[tr], X.iloc[te], y.iloc[tr], y.iloc[te]