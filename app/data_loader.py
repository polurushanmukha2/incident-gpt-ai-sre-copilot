import json
from pathlib import Path

import pandas as pd


BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"


def load_alerts() -> list[dict]:
    with open(DATA_DIR / "alerts.json", "r", encoding="utf-8") as file:
        return json.load(file)


def load_logs() -> list[dict]:
    with open(DATA_DIR / "logs.json", "r", encoding="utf-8") as file:
        return json.load(file)


def load_metrics() -> pd.DataFrame:
    return pd.read_csv(DATA_DIR / "metrics.csv")