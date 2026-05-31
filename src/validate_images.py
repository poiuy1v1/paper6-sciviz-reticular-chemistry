"""Image ingestion checks for the v96 real-image smoke test."""

from __future__ import annotations

from pathlib import Path

import pandas as pd

from hash_utils import compute_artifact_record
from schema import IMAGE_INVENTORY_COLUMNS


def attach_image_metadata(labels_df: pd.DataFrame, project_root: Path) -> pd.DataFrame:
    """Attach byte hash, found flag, byte size, and extension to label rows."""
    out = labels_df.copy()
    records = [compute_artifact_record(row.to_dict(), project_root) for _, row in out.iterrows()]
    for column in ["artifact_hash", "image_found", "image_file_size_bytes", "image_extension"]:
        out[column] = [record[column] for record in records]
    return out


def image_inventory(results_df: pd.DataFrame) -> pd.DataFrame:
    """Return the v96 image inventory table."""
    return results_df[IMAGE_INVENTORY_COLUMNS].copy()


def write_image_inventory(results_df: pd.DataFrame, output_path: str | Path) -> Path:
    """Write image inventory CSV."""
    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    image_inventory(results_df).to_csv(path, index=False)
    return path
