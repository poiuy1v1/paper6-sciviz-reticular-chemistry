"""Load and validate manual labels for the v95 real-label smoke test."""

from __future__ import annotations

from pathlib import Path

import pandas as pd

from schema import REQUIRED_LABEL_COLUMNS, coerce_binary_labels, require_columns


LABELS_NOT_FOUND_MESSAGE = (
    "labels.csv not found. Copy data/labels/labels_template.csv to "
    "data/labels/labels.csv and fill manual 0/1 labels."
)


def load_labels(labels_path: str | Path) -> pd.DataFrame:
    """Read labels.csv and validate required columns, metadata, and binary labels."""
    path = Path(labels_path)
    if not path.exists():
        raise FileNotFoundError(LABELS_NOT_FOUND_MESSAGE)

    df = pd.read_csv(path, keep_default_na=False)
    require_columns(df, REQUIRED_LABEL_COLUMNS)
    return coerce_binary_labels(df)
