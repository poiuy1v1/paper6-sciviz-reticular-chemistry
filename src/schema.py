"""Schema constants and validators for the v97 10-image checked smoke test."""

from __future__ import annotations

from typing import Iterable

import pandas as pd


IDENTIFIER_COLUMNS = [
    "run_id",
    "spec_id",
    "method_group",
    "model_name",
    "model_version",
    "seed",
    "prompt_hash",
    "controlnet_manifest",
    "image_path",
]

IMAGE_METADATA_COLUMNS = [
    "artifact_hash",
    "image_found",
    "image_file_size_bytes",
    "image_extension",
]

METADATA_COLUMNS = [
    "label_source",
    "annotation_status",
    "annotator_id",
    "annotation_notes",
]

MANUAL_LABEL_COLUMNS = [
    "laser_present",
    "fundamental_1064_present",
    "shg_532_present",
    "sample_present",
    "detector_present",
    "filter_present",
    "beam_path_continuous",
    "component_order_valid",
    "residual_beam_handled",
    "label_consistency",
]

SCORE_COLUMNS = [
    "S_setup",
    "S_grammar",
    "S_label",
    "S_total",
    "pass_fail",
    "grammar_mode",
    "evidence_status",
    "manuscript_ready_row",
]

ALLOWED_LABEL_SOURCES = {
    "example_dummy",
    "manual_author",
    "manual_expert",
    "unknown",
}

ALLOWED_ANNOTATION_STATUSES = {
    "example",
    "draft_manual",
    "checked_manual",
    "excluded",
}

ALLOWED_EVIDENCE_STATUSES = {
    "example_only",
    "real_image_draft_label",
    "real_image_checked_label",
    "missing_image",
    "excluded",
}

SUPPORTED_IMAGE_EXTENSIONS = {".png", ".jpg", ".jpeg", ".webp"}

REQUIRED_LABEL_COLUMNS = IDENTIFIER_COLUMNS + METADATA_COLUMNS + MANUAL_LABEL_COLUMNS
RESULT_COLUMNS = IDENTIFIER_COLUMNS + IMAGE_METADATA_COLUMNS + METADATA_COLUMNS + MANUAL_LABEL_COLUMNS + SCORE_COLUMNS

MANIFEST_COLUMNS = [
    "run_id",
    "spec_id",
    "method_group",
    "model_name",
    "model_version",
    "seed",
    "prompt_hash",
    "controlnet_manifest",
    "image_path",
    "artifact_hash",
    "image_found",
    "image_file_size_bytes",
    "image_extension",
    "label_source",
    "annotation_status",
    "annotator_id",
    "evidence_status",
    "manuscript_ready_row",
    "S_setup",
    "S_grammar",
    "S_label",
    "S_total",
    "pass_fail",
    "grammar_mode",
]

IMAGE_INVENTORY_COLUMNS = [
    "image_path",
    "image_found",
    "image_file_size_bytes",
    "image_extension",
    "method_group",
    "spec_id",
    "run_id",
    "artifact_hash",
]

METHOD_ORDER = ["baseline_naive", "structured_sciviz"]


def require_columns(df: pd.DataFrame, required: Iterable[str]) -> None:
    """Raise a clear error if required columns are absent."""
    missing = [column for column in required if column not in df.columns]
    if missing:
        joined = ", ".join(missing)
        raise ValueError(f"Missing required column(s): {joined}")


def validate_binary_labels(df: pd.DataFrame) -> None:
    """Validate that all manual annotation columns contain only 0/1 values."""
    require_columns(df, MANUAL_LABEL_COLUMNS)
    for column in MANUAL_LABEL_COLUMNS:
        values = pd.to_numeric(df[column], errors="coerce")
        invalid_mask = values.isna() | ~values.isin([0, 1])
        if invalid_mask.any():
            invalid_values = sorted({str(value) for value in df.loc[invalid_mask, column].tolist()})
            joined = ", ".join(invalid_values)
            raise ValueError(
                f"Non-binary manual labels found in column '{column}': {joined}. "
                "Manual label columns must contain only 0/1 values."
            )


def validate_metadata(df: pd.DataFrame) -> None:
    """Validate v97 label provenance and annotation status values."""
    require_columns(df, METADATA_COLUMNS)

    invalid_sources = sorted(set(df.loc[~df["label_source"].isin(ALLOWED_LABEL_SOURCES), "label_source"]))
    if invalid_sources:
        raise ValueError(
            "Invalid label_source value(s): "
            + ", ".join(map(str, invalid_sources))
            + ". Allowed values are: "
            + ", ".join(sorted(ALLOWED_LABEL_SOURCES))
        )

    invalid_statuses = sorted(
        set(df.loc[~df["annotation_status"].isin(ALLOWED_ANNOTATION_STATUSES), "annotation_status"])
    )
    if invalid_statuses:
        raise ValueError(
            "Invalid annotation_status value(s): "
            + ", ".join(map(str, invalid_statuses))
            + ". Allowed values are: "
            + ", ".join(sorted(ALLOWED_ANNOTATION_STATUSES))
        )


def coerce_binary_labels(df: pd.DataFrame) -> pd.DataFrame:
    """Return a copy with validated manual labels as integers and metadata as strings."""
    validate_binary_labels(df)
    validate_metadata(df)
    out = df.copy()
    for column in MANUAL_LABEL_COLUMNS:
        out[column] = pd.to_numeric(out[column], errors="raise").astype(int)
    for column in METADATA_COLUMNS:
        out[column] = out[column].fillna("").astype(str)
    return out


def assign_evidence_status(row: pd.Series | dict[str, object]) -> str:
    """Assign conservative v97 evidence status from image and label state."""
    annotation_status = str(row.get("annotation_status", ""))
    label_source = str(row.get("label_source", ""))
    image_found = bool(row.get("image_found", False))

    if annotation_status == "excluded":
        return "excluded"
    if not image_found:
        return "missing_image"
    if label_source == "example_dummy" or annotation_status == "example":
        return "example_only"
    if annotation_status == "draft_manual":
        return "real_image_draft_label"
    if annotation_status == "checked_manual":
        return "real_image_checked_label"
    return "example_only"


def assign_manuscript_ready_row(row: pd.Series | dict[str, object]) -> bool:
    """Return true only for checked manual-source rows with real image evidence."""
    return (
        bool(row.get("image_found", False))
        and str(row.get("annotation_status", "")) == "checked_manual"
        and str(row.get("label_source", "")) in {"manual_author", "manual_expert"}
        and str(row.get("evidence_status", "")) == "real_image_checked_label"
    )


def interpretation_status(evidence_statuses: Iterable[str], ready_for_manuscript_insertion: bool = False) -> str:
    """Summarize whether outputs are workflow-only, draft, checked, or manuscript-ready."""
    if ready_for_manuscript_insertion:
        return "manuscript_ready_smoketest"
    statuses = set(evidence_statuses)
    if "real_image_checked_label" in statuses:
        return "checked_real_image_smoketest"
    if "real_image_draft_label" in statuses:
        return "draft_real_image_smoketest"
    return "workflow_only"
