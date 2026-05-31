"""Run the v97 10-real-checked-image smoke-test SHG SciViz benchmark."""

from __future__ import annotations

import argparse
import shutil
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import pandas as pd

from bootstrap_ci import compute_bootstrap_confidence_intervals
from build_manifest import write_manifest_jsonl
from load_labels import load_labels
from readiness import compute_readiness_report
from schema import RESULT_COLUMNS, interpretation_status
from score_setup import ordered_by_method, score_labels, summary_by_method
from validate_images import attach_image_metadata, write_image_inventory


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Run the v97 SHG 10-image checked smoke-test benchmark.")
    parser.add_argument("--labels", default="data/labels/labels.csv", help="Path to manual labels CSV.")
    parser.add_argument("--bootstrap-resamples", type=int, default=5000, help="Bootstrap resamples.")
    parser.add_argument("--bootstrap-seed", type=int, default=97, help="Deterministic bootstrap seed.")
    return parser.parse_args()


def project_root() -> Path:
    return Path(__file__).resolve().parents[1]


def ensure_output_dirs(root: Path) -> dict[str, Path]:
    outputs = {
        "tables": root / "outputs" / "tables",
        "manifests": root / "outputs" / "manifests",
        "figures": root / "outputs" / "figures",
    }
    for path in outputs.values():
        path.mkdir(parents=True, exist_ok=True)
    return outputs


def ensure_labels_csv(labels_path: str | Path, root: Path) -> Path:
    """Create labels.csv from pending sheet if missing, per v97 workflow."""
    path = Path(labels_path)
    if not path.is_absolute():
        path = root / path
    if path.exists():
        return path
    pending = root / "data" / "labels" / "labels_pending_real_images.csv"
    if path.name == "labels.csv" and pending.exists():
        path.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(pending, path)
        print("WARNING: labels.csv was missing and was created from labels_pending_real_images.csv.")
    return path


def missing_images_report(results: pd.DataFrame) -> pd.DataFrame:
    columns = [
        "run_id",
        "spec_id",
        "method_group",
        "seed",
        "image_path",
        "artifact_hash",
        "image_found",
        "image_file_size_bytes",
        "image_extension",
        "warning",
    ]
    missing = results.loc[~results["image_found"].astype(bool), columns[:-1]].copy()
    missing["warning"] = "Image file not found; placeholder artifact_hash was computed."
    return missing[columns]


def annotation_status_summary(results: pd.DataFrame) -> pd.DataFrame:
    return (
        results.groupby(["method_group", "label_source", "annotation_status"], sort=False)
        .size()
        .reset_index(name="N")
    )


def evidence_status_summary(results: pd.DataFrame) -> pd.DataFrame:
    return (
        results.groupby(["method_group", "evidence_status"], sort=False)
        .size()
        .reset_index(name="N")
    )


def plot_summary_bar(summary: pd.DataFrame, output_path: Path) -> None:
    fig, ax = plt.subplots(figsize=(6, 4))
    ax.bar(summary["method_group"], summary["mean_S_total"])
    ax.set_ylim(0, 1)
    ax.set_ylabel("Mean S_total")
    ax.set_xlabel("Method group")
    ax.set_title("Mean SHG Setup Plausibility Score")
    fig.tight_layout()
    fig.savefig(output_path, dpi=150)
    plt.close(fig)


def plot_score_distribution(results: pd.DataFrame, output_path: Path) -> None:
    methods = list(results["method_group"].drop_duplicates())
    fig, ax = plt.subplots(figsize=(6, 4))
    for index, method in enumerate(methods):
        values = results.loc[results["method_group"] == method, "S_total"].to_numpy()
        if len(values) == 1:
            x_values = [index]
        else:
            x_values = [
                index + (item - (len(values) - 1) / 2) * 0.08
                for item in range(len(values))
            ]
        ax.scatter(x_values, values)
    ax.set_xticks(range(len(methods)))
    ax.set_xticklabels(methods)
    ax.set_ylim(0, 1)
    ax.set_ylabel("S_total")
    ax.set_xlabel("Method group")
    ax.set_title("S_total Distribution by Method")
    fig.tight_layout()
    fig.savefig(output_path, dpi=150)
    plt.close(fig)


def plot_image_availability(summary: pd.DataFrame, output_path: Path) -> None:
    methods = summary["method_group"].tolist()
    x_positions = list(range(len(methods)))
    found = summary["n_images_found"].tolist()
    missing = summary["n_images_missing"].tolist()

    fig, ax = plt.subplots(figsize=(6, 4))
    ax.bar([x - 0.2 for x in x_positions], found, width=0.4, label="found")
    ax.bar([x + 0.2 for x in x_positions], missing, width=0.4, label="missing")
    ax.set_xticks(x_positions)
    ax.set_xticklabels(methods)
    ax.set_ylabel("Image count")
    ax.set_xlabel("Method group")
    ax.set_title("Image Availability by Method")
    ax.legend()
    fig.tight_layout()
    fig.savefig(output_path, dpi=150)
    plt.close(fig)


def plot_manuscript_readiness(results: pd.DataFrame, output_path: Path) -> None:
    grouped = (
        results.groupby(["method_group", "manuscript_ready_row"], sort=False)
        .size()
        .unstack(fill_value=0)
    )
    methods = list(grouped.index)
    x_positions = list(range(len(methods)))
    ready_false = [int(grouped.loc[method].get(False, 0)) for method in methods]
    ready_true = [int(grouped.loc[method].get(True, 0)) for method in methods]

    fig, ax = plt.subplots(figsize=(6, 4))
    ax.bar([x - 0.2 for x in x_positions], ready_true, width=0.4, label="ready")
    ax.bar([x + 0.2 for x in x_positions], ready_false, width=0.4, label="not ready")
    ax.set_xticks(x_positions)
    ax.set_xticklabels(methods)
    ax.set_ylabel("Row count")
    ax.set_xlabel("Method group")
    ax.set_title("Manuscript Readiness by Method")
    ax.legend()
    fig.tight_layout()
    fig.savefig(output_path, dpi=150)
    plt.close(fig)


def run(labels_path: str | Path, n_resamples: int = 5000, bootstrap_seed: int = 97) -> dict[str, Path]:
    root = project_root()
    outputs = ensure_output_dirs(root)
    resolved_labels_path = ensure_labels_csv(labels_path, root)
    labels = load_labels(resolved_labels_path)
    with_images = attach_image_metadata(labels, root)
    scored = ordered_by_method(score_labels(with_images))
    scored = scored[RESULT_COLUMNS]

    readiness = compute_readiness_report(scored)
    ready_for_manuscript = bool(readiness.loc[0, "ready_for_manuscript_insertion"])

    results_path = outputs["tables"] / "benchmark_results.csv"
    summary_path = outputs["tables"] / "summary_by_method.csv"
    bootstrap_path = outputs["tables"] / "bootstrap_confidence_intervals.csv"
    missing_images_path = outputs["tables"] / "missing_images_report.csv"
    annotation_status_path = outputs["tables"] / "annotation_status_summary.csv"
    evidence_status_path = outputs["tables"] / "evidence_status_summary.csv"
    image_inventory_path = outputs["tables"] / "image_inventory.csv"
    readiness_path = outputs["tables"] / "manuscript_readiness_report.csv"
    manifest_path = outputs["manifests"] / "manifest.jsonl"
    summary_plot_path = outputs["figures"] / "summary_barplot.png"
    distribution_plot_path = outputs["figures"] / "score_distribution.png"
    image_availability_plot_path = outputs["figures"] / "image_availability_barplot.png"
    readiness_plot_path = outputs["figures"] / "manuscript_readiness_barplot.png"

    scored.to_csv(results_path, index=False)
    summary = summary_by_method(scored, ready_for_manuscript_insertion=ready_for_manuscript)
    summary.to_csv(summary_path, index=False)
    bootstrap = compute_bootstrap_confidence_intervals(
        scored,
        n_resamples=n_resamples,
        seed=bootstrap_seed,
    )
    bootstrap.to_csv(bootstrap_path, index=False)
    missing = missing_images_report(scored)
    missing.to_csv(missing_images_path, index=False)
    annotation_summary = annotation_status_summary(scored)
    annotation_summary.to_csv(annotation_status_path, index=False)
    evidence_summary = evidence_status_summary(scored)
    evidence_summary.to_csv(evidence_status_path, index=False)
    write_image_inventory(scored, image_inventory_path)
    readiness.to_csv(readiness_path, index=False)
    write_manifest_jsonl(scored, manifest_path)
    plot_summary_bar(summary, summary_plot_path)
    plot_score_distribution(scored, distribution_plot_path)
    plot_image_availability(summary, image_availability_plot_path)
    plot_manuscript_readiness(scored, readiness_plot_path)

    overall_interpretation = interpretation_status(
        scored["evidence_status"],
        ready_for_manuscript_insertion=ready_for_manuscript,
    )
    if not missing.empty:
        print(f"WARNING: {len(missing)} image file(s) were missing. See {missing_images_path}.")
    if (scored["label_source"] == "example_dummy").any():
        print("WARNING: labels.csv contains example_dummy labels. Outputs are not real benchmark evidence.")
    if not ready_for_manuscript:
        print("WARNING: ready_for_manuscript_insertion is false.")
    print(f"interpretation_status: {overall_interpretation}")
    if (bootstrap["warning"].fillna("") != "").any():
        print("WARNING: one or more bootstrap confidence intervals were reported as NA.")

    return {
        "benchmark_results": results_path,
        "summary_by_method": summary_path,
        "bootstrap_confidence_intervals": bootstrap_path,
        "missing_images_report": missing_images_path,
        "annotation_status_summary": annotation_status_path,
        "evidence_status_summary": evidence_status_path,
        "image_inventory": image_inventory_path,
        "manuscript_readiness_report": readiness_path,
        "manifest": manifest_path,
        "summary_barplot": summary_plot_path,
        "score_distribution": distribution_plot_path,
        "image_availability_barplot": image_availability_plot_path,
        "manuscript_readiness_barplot": readiness_plot_path,
    }


def main() -> None:
    args = parse_args()
    try:
        paths = run(args.labels, args.bootstrap_resamples, args.bootstrap_seed)
    except FileNotFoundError as exc:
        raise SystemExit(str(exc)) from exc
    for name, path in paths.items():
        print(f"{name}: {path}")


if __name__ == "__main__":
    main()
