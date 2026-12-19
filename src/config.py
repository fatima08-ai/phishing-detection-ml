"""Project configuration shared by all members."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

RANDOM_STATE = 42
TEST_SIZE = 0.20
CV_FOLDS = 5

RAW_DIR = ROOT / "data" / "raw"
SPLIT_DIR = ROOT / "data" / "processed"
METRICS_DIR = ROOT / "results" / "metrics"
PRED_DIR = ROOT / "results" / "predictions"
TUNING_DIR = ROOT / "results" / "tuning"