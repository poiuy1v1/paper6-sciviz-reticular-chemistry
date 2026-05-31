"""Deterministic bootstrap confidence intervals for v97 smoke-test outputs."""

from __future__ import annotations

import numpy as np
import pandas as pd

from schema import METHOD_ORDER


def _as_numeric_array(values: pd.Series | np.ndarray | list[float]) -> np.ndarray:
    array = np.asarray(values, dtype=float)
    if array.size == 0:
        raise ValueError("Cannot bootstrap an empty array.")
    return array


def bootstrap_stat_ci(
    values: pd.Series | np.ndarray | list[float],
    n_resamples: int = 5000,
    seed: int = 97,
) -> tuple[float, float, float]:
    """Return observed mean and a percentile 95% bootstrap CI."""
    array = _as_numeric_array(values)
    rng = np.random.default_rng(seed)
    draws = rng.choice(array, size=(n_resamples, array.size), replace=True)
    bootstrap_stats = draws.mean(axis=1)
    lower, upper = np.percentile(bootstrap_stats, [2.5, 97.5])
    estimate = float(array.mean())
    return estimate, float(lower), float(upper)


def bootstrap_difference_ci(
    structured_values: pd.Series | np.ndarray | list[float],
    baseline_values: pd.Series | np.ndarray | list[float],
    n_resamples: int = 5000,
    seed: int = 97,
) -> tuple[float, float, float]:
    """Return structured minus baseline mean difference and 95% bootstrap CI."""
    structured = _as_numeric_array(structured_values)
    baseline = _as_numeric_array(baseline_values)
    rng = np.random.default_rng(seed)
    structured_draws = rng.choice(structured, size=(n_resamples, structured.size), replace=True)
    baseline_draws = rng.choice(baseline, size=(n_resamples, baseline.size), replace=True)
    diffs = structured_draws.mean(axis=1) - baseline_draws.mean(axis=1)
    lower, upper = np.percentile(diffs, [2.5, 97.5])
    estimate = float(structured.mean() - baseline.mean())
    return estimate, float(lower), float(upper)


def _na_ci_row(
    scope: str,
    method_group: str,
    comparison: str,
    metric: str,
    estimate: float,
    n_resamples: int,
    seed: int,
    warning: str,
) -> dict[str, object]:
    return {
        "scope": scope,
        "method_group": method_group,
        "comparison": comparison,
        "metric": metric,
        "estimate": estimate,
        "ci_lower": np.nan,
        "ci_upper": np.nan,
        "n_resamples": n_resamples,
        "seed": seed,
        "warning": warning,
    }


def compute_bootstrap_confidence_intervals(
    df: pd.DataFrame,
    n_resamples: int = 5000,
    seed: int = 97,
) -> pd.DataFrame:
    """Compute group-level and method-difference bootstrap intervals."""
    rows: list[dict[str, object]] = []
    for method in METHOD_ORDER:
        method_df = df.loc[df["method_group"] == method]
        if method_df.empty:
            continue
        for metric, source_column in [
            ("mean_S_total", "S_total"),
            ("pass_rate", "pass_fail"),
        ]:
            values = method_df[source_column].astype(float)
            if len(values) < 2:
                rows.append(
                    _na_ci_row(
                        "method_group",
                        method,
                        "",
                        metric,
                        float(values.mean()),
                        n_resamples,
                        seed,
                        f"CI not computed for {method}: fewer than 2 rows.",
                    )
                )
                continue
            estimate, lower, upper = bootstrap_stat_ci(values, n_resamples=n_resamples, seed=seed)
            rows.append(
                {
                    "scope": "method_group",
                    "method_group": method,
                    "comparison": "",
                    "metric": metric,
                    "estimate": estimate,
                    "ci_lower": lower,
                    "ci_upper": upper,
                    "n_resamples": n_resamples,
                    "seed": seed,
                    "warning": "",
                }
            )

    baseline = df.loc[df["method_group"] == "baseline_naive"]
    structured = df.loc[df["method_group"] == "structured_sciviz"]
    if not baseline.empty and not structured.empty:
        for metric, source_column in [
            ("mean_S_total", "S_total"),
            ("pass_rate", "pass_fail"),
        ]:
            baseline_values = baseline[source_column].astype(float)
            structured_values = structured[source_column].astype(float)
            if len(baseline_values) < 2 or len(structured_values) < 2:
                rows.append(
                    _na_ci_row(
                        "method_difference",
                        "",
                        "structured_sciviz_minus_baseline_naive",
                        metric,
                        float(structured_values.mean() - baseline_values.mean()),
                        n_resamples,
                        seed,
                        "CI not computed for method difference: one or more method groups has fewer than 2 rows.",
                    )
                )
                continue
            estimate, lower, upper = bootstrap_difference_ci(
                structured_values,
                baseline_values,
                n_resamples=n_resamples,
                seed=seed,
            )
            rows.append(
                {
                    "scope": "method_difference",
                    "method_group": "",
                    "comparison": "structured_sciviz_minus_baseline_naive",
                    "metric": metric,
                    "estimate": estimate,
                    "ci_lower": lower,
                    "ci_upper": upper,
                    "n_resamples": n_resamples,
                    "seed": seed,
                    "warning": "",
                }
            )

    return pd.DataFrame(rows)
