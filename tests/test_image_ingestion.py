from __future__ import annotations

import hashlib
import sys
from pathlib import Path

import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[1]
SRC_DIR = PROJECT_ROOT / "src"
sys.path.insert(0, str(SRC_DIR))

from hash_utils import compute_artifact_record, placeholder_hash
from run_benchmark import run
from schema import assign_evidence_status, assign_manuscript_ready_row


def base_row(**overrides):
    row = {
        "run_id": "run_001",
        "spec_id": "spec_001",
        "method_group": "baseline_naive",
        "model_name": "manual_placeholder",
        "model_version": "v97",
        "seed": 1,
        "prompt_hash": "NA",
        "controlnet_manifest": "NA",
        "image_path": "missing.png",
        "label_source": "manual_author",
        "annotation_status": "checked_manual",
        "annotator_id": "author_1",
        "annotation_notes": "",
        "laser_present": 1,
        "fundamental_1064_present": 1,
        "shg_532_present": 1,
        "sample_present": 1,
        "detector_present": 1,
        "filter_present": 1,
        "beam_path_continuous": 1,
        "component_order_valid": 1,
        "residual_beam_handled": 1,
        "label_consistency": 1,
    }
    row.update(overrides)
    return row


def test_missing_images_produce_placeholder_hash_and_false_flag(tmp_path):
    row = base_row(run_id="missing_001", spec_id="spec_missing", method_group="baseline_naive", seed=77)
    record = compute_artifact_record(row, tmp_path)
    expected_hash = placeholder_hash("missing_001", "spec_missing", "baseline_naive", 77)
    assert record["artifact_hash"] == expected_hash
    assert record["image_found"] is False
    assert record["image_file_size_bytes"] == 0
    assert record["image_extension"] == ""


def test_existing_image_produces_byte_hash_and_metadata(tmp_path):
    image_dir = tmp_path / "data" / "images" / "baseline_naive"
    image_dir.mkdir(parents=True)
    image_path = image_dir / "example.PNG"
    image_bytes = b"not decoded, just hashed"
    image_path.write_bytes(image_bytes)
    row = base_row(image_path="data/images/baseline_naive/example.PNG")
    record = compute_artifact_record(row, tmp_path)
    assert record["artifact_hash"] == hashlib.sha256(image_bytes).hexdigest()
    assert record["image_found"] is True
    assert record["image_file_size_bytes"] == len(image_bytes)
    assert record["image_extension"] == ".png"


def test_annotation_status_summary_output_is_created():
    outputs = run(PROJECT_ROOT / "data" / "labels" / "labels.csv", n_resamples=100, bootstrap_seed=97)
    path = outputs["annotation_status_summary"]
    assert path.exists()
    summary = pd.read_csv(path)
    assert {"method_group", "label_source", "annotation_status", "N"}.issubset(summary.columns)


def test_missing_images_report_output_is_created():
    outputs = run(PROJECT_ROOT / "data" / "labels" / "labels.csv", n_resamples=100, bootstrap_seed=97)
    path = outputs["missing_images_report"]
    assert path.exists()
    report = pd.read_csv(path)
    assert {"run_id", "image_path", "artifact_hash", "image_found", "warning"}.issubset(report.columns)


def test_evidence_status_summary_output_is_created():
    outputs = run(PROJECT_ROOT / "data" / "labels" / "labels.csv", n_resamples=100, bootstrap_seed=97)
    path = outputs["evidence_status_summary"]
    assert path.exists()
    summary = pd.read_csv(path)
    assert {"method_group", "evidence_status", "N"}.issubset(summary.columns)


def test_image_inventory_output_is_created():
    outputs = run(PROJECT_ROOT / "data" / "labels" / "labels.csv", n_resamples=100, bootstrap_seed=97)
    path = outputs["image_inventory"]
    assert path.exists()
    inventory = pd.read_csv(path)
    assert {
        "image_path",
        "image_found",
        "image_file_size_bytes",
        "image_extension",
        "method_group",
        "spec_id",
        "run_id",
        "artifact_hash",
    }.issubset(inventory.columns)


def test_evidence_status_assignment_follows_rules():
    assert assign_evidence_status({"annotation_status": "excluded", "image_found": True}) == "excluded"
    assert assign_evidence_status({"annotation_status": "checked_manual", "image_found": False}) == "missing_image"
    assert (
        assign_evidence_status(
            {"annotation_status": "example", "label_source": "example_dummy", "image_found": True}
        )
        == "example_only"
    )
    assert (
        assign_evidence_status(
            {"annotation_status": "draft_manual", "label_source": "manual_author", "image_found": True}
        )
        == "real_image_draft_label"
    )
    assert (
        assign_evidence_status(
            {"annotation_status": "checked_manual", "label_source": "manual_author", "image_found": True}
        )
        == "real_image_checked_label"
    )


def test_manuscript_ready_row_is_true_only_for_checked_manual_rows_with_real_images():
    ready_row = {
        "image_found": True,
        "annotation_status": "checked_manual",
        "label_source": "manual_author",
        "evidence_status": "real_image_checked_label",
    }
    assert assign_manuscript_ready_row(ready_row) is True
    assert assign_manuscript_ready_row({**ready_row, "image_found": False}) is False
    assert assign_manuscript_ready_row({**ready_row, "annotation_status": "draft_manual"}) is False
    assert assign_manuscript_ready_row({**ready_row, "label_source": "example_dummy"}) is False
