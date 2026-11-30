from functools import lru_cache

import pandas as pd

from app.config import DATA_PATH, DATASET_TARGET_COLUMN, REQUIRED_COLUMNS
from app.errors import DatasetUnavailableError


@lru_cache(maxsize=1)
def load_dataset() -> pd.DataFrame:
    if not DATA_PATH.is_file():
        raise DatasetUnavailableError(f"Dataset not found: {DATA_PATH.name}")

    try:
        frame = pd.read_csv(DATA_PATH)
    except Exception as exc:
        raise DatasetUnavailableError("Dataset could not be read", str(exc)) from exc

    missing = sorted(set(REQUIRED_COLUMNS) - set(frame.columns))
    if missing:
        raise DatasetUnavailableError("Dataset is missing required columns", ", ".join(missing))

    return frame


def career_paths() -> list[str]:
    values = load_dataset()[DATASET_TARGET_COLUMN].dropna().astype(str)
    return sorted(values.unique().tolist())


def dataset_summary() -> dict:
    frame = load_dataset()
    missing_values = {
        str(column): int(count)
        for column, count in frame.isna().sum().items()
        if count
    }
    return {
        "rows": int(len(frame)),
        "columns": int(len(frame.columns)),
        "career_path_count": len(career_paths()),
        "missing_values": missing_values,
    }
