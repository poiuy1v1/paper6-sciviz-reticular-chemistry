"""Scoring and aggregation for SHG optical setup plausibility labels."""

from __future__ import annotations

import pandas as pd

from schema import (
    MANUAL_LABEL_COLUMNS,
    METHOD_ORDER,
    RESULT_COLUMNS,
    assign_evidence_status,
    assign_manuscript_ready_row,
    coerce_binary_labels,
    interpretation_status,
)


def score_labels(df: pd.DataFrame) -> pd.DataFrame:
    """Compute v97 setup, grammar proxy, label, total, pass/fail, and readiness fields."""
    out = coerce_binary_labels(df)
    out["S_setup"] = out[MANUAL_LABEL_COLUMNS].mean(axis=1)
    out["S_grammar"] = out["S_setup"]
    out["grammar_mode"] = "minimal_proxy"
    out["S_label"] = out["label_consistency"].astype(float)
    out["S_total"] = 0.6 * out["S_setup"] + 0.25 * out["S_grammar"] + 0.15 * out["S_label"]
    out["pass_fail"] = (out["S_total"] >= 0.8) & (out["S_setup"] >= 0.8)
    out["evidence_status"] = out.apply(assign_evidence_status, axis=1)
    out["manuscript_ready_row"] = out.apply(assign_manuscript_ready_row, axis=1)
    return out


def ordered_by_method(df: pd.DataFrame) -> pd.DataFrame:
    """Return rows ordered by the expected v97 method sequence when present."""
    order_map = {method: index for index, method in enumerate(METHOD_ORDER)}
    out = df.copy()
    out["_method_order"] = out["method_group"].map(order_map).fillna(len(order_map)).astype(int)
    out = out.sort_values(["_method_order", "method_group", "run_id"]).drop(columns=["_method_order"])
    return out.reset_index(drop=True)


def summary_by_method(df: pd.DataFrame, ready_for_manuscript_insertion: bool = False) -> pd.DataFrame:
    """Aggregate benchmark scores, image availability, annotation metadata, and readiness by method."""
    ordered = ordered_by_method(df)
    rows: list[dict[str, object]] = []
    for method, group in ordered.groupby("method_group", sort=False):
        rows.append(
            {
                "method_group": method,
                "N": int(len(group)),
                "mean_S_setup": float(group["S_setup"].mean()),
                "median_S_setup": float(group["S_setup"].median()),
                "std_S_setup": float(group["S_setup"].std()) if len(group) > 1 else 0.0,
                "mean_S_total": float(group["S_total"].mean()),
                "median_S_total": float(group["S_total"].median()),
                "std_S_total": float(group["S_total"].std()) if len(group) > 1 else 0.0,
                "pass_rate": float(group["pass_fail"].mean()),
                "n_images_found": int(group["image_found"].astype(bool).sum()),
                "n_images_missing": int((~group["image_found"].astype(bool)).sum()),
                "n_example_labels": int((group["label_source"] == "example_dummy").sum()),
                "n_manual_author_labels": int((group["label_source"] == "manual_author").sum()),
                "n_checked_manual_labels": int((group["annotation_status"] == "checked_manual").sum()),
                "n_real_image_checked_labels": int(
                    (group["evidence_status"] == "real_image_checked_label").sum()
                ),
                "n_manuscript_ready_rows": int(group["manuscript_ready_row"].astype(bool).sum()),
                "interpretation_status": interpretation_status(
                    group["evidence_status"],
                    ready_for_manuscript_insertion=ready_for_manuscript_insertion,
                ),
            }
        )
    return pd.DataFrame(rows)


def result_columns_available(df: pd.DataFrame) -> list[str]:
    """Return canonical result columns present in a DataFrame."""
    return [column for column in RESULT_COLUMNS if column in df.columns]
