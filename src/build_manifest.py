"""Write JSONL manifests for scored benchmark rows."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd

from schema import MANIFEST_COLUMNS, require_columns


def _json_safe(value: Any) -> Any:
    if isinstance(value, (np.bool_, bool)):
        return bool(value)
    if isinstance(value, (np.integer,)):
        return int(value)
    if isinstance(value, (np.floating,)):
        return float(value)
    if pd.isna(value):
        return None
    return value


def write_manifest_jsonl(df: pd.DataFrame, output_path: str | Path) -> Path:
    """Write one valid JSON object per benchmark row."""
    require_columns(df, MANIFEST_COLUMNS)
    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as handle:
        for _, row in df.iterrows():
            record = {column: _json_safe(row[column]) for column in MANIFEST_COLUMNS}
            handle.write(json.dumps(record, sort_keys=True) + "\n")
    return path
