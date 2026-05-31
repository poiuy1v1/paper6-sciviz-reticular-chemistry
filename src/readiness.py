"""Manuscript insertion readiness checks for v97."""

from __future__ import annotations

from pathlib import Path

import pandas as pd


REQUIRED_METHOD_COUNTS = {
    "baseline_naive": 5,
    "structured_sciviz": 5,
}


def compute_readiness_report(results_df: pd.DataFrame) -> pd.DataFrame:
    """Return a one-row readiness report for manuscript insertion."""
    n_rows = int(len(results_df))
    n_images_found = int(results_df["image_found"].astype(bool).sum())
    n_images_missing = int((~results_df["image_found"].astype(bool)).sum())
    n_checked_manual = int((results_df["annotation_status"] == "checked_manual").sum())
    n_manual_author = int((results_df["label_source"] == "manual_author").sum())
    n_manual_expert = int((results_df["label_source"] == "manual_expert").sum())
    n_manuscript_ready_rows = int(results_df["manuscript_ready_row"].astype(bool).sum())

    method_counts = results_df["method_group"].value_counts().to_dict()
    both_method_groups_present = all(method in method_counts for method in REQUIRED_METHOD_COUNTS)
    each_method_group_has_exactly_5_rows = all(
        int(method_counts.get(method, 0)) == count for method, count in REQUIRED_METHOD_COUNTS.items()
    )
    all_images_found = n_rows > 0 and n_images_found == n_rows
    all_rows_checked_manual = n_rows > 0 and n_checked_manual == n_rows
    all_rows_manual_source = n_rows > 0 and (n_manual_author + n_manual_expert) == n_rows
    all_rows_manuscript_ready = n_rows > 0 and n_manuscript_ready_rows == n_rows

    ready = (
        n_rows == 10
        and n_images_found == 10
        and n_images_missing == 0
        and n_manuscript_ready_rows == 10
        and both_method_groups_present
        and each_method_group_has_exactly_5_rows
    )

    return pd.DataFrame(
        [
            {
                "total_rows": n_rows,
                "n_rows": n_rows,
                "n_images_found": n_images_found,
                "n_images_missing": n_images_missing,
                "n_checked_manual": n_checked_manual,
                "n_manual_author": n_manual_author,
                "n_manual_expert": n_manual_expert,
                "n_manuscript_ready_rows": n_manuscript_ready_rows,
                "all_images_found": all_images_found,
                "all_rows_checked_manual": all_rows_checked_manual,
                "all_rows_manual_source": all_rows_manual_source,
                "all_rows_manuscript_ready": all_rows_manuscript_ready,
                "both_method_groups_present": both_method_groups_present,
                "each_method_group_has_exactly_5_rows": each_method_group_has_exactly_5_rows,
                "ready_for_manuscript_insertion": ready,
            }
        ]
    )


def write_readiness_report(results_df: pd.DataFrame, output_path: str | Path) -> Path:
    """Write the one-row manuscript readiness report."""
    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    compute_readiness_report(results_df).to_csv(path, index=False)
    return path
