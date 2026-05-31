from __future__ import annotations

import json
import math
import sys
from pathlib import Path

import pandas as pd
import pytest


PROJECT_ROOT = Path(__file__).resolve().parents[1]
SRC_DIR = PROJECT_ROOT / "src"
sys.path.insert(0, str(SRC_DIR))

from bootstrap_ci import compute_bootstrap_confidence_intervals
from build_manifest import write_manifest_jsonl
from schema import MANIFEST_COLUMNS, validate_binary_labels
from score_setup import score_labels, summary_by_method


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
        "artifact_hash": "abc123",
        "image_found": False,
        "image_file_size_bytes": 0,
        "image_extension": "",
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
        "residual_beam_handled": 0,
        "label_consistency": 1,
    }
    row.update(overrides)
    return row


def test_s_setup_calculation():
    scored = score_labels(pd.DataFrame([base_row()]))
    assert scored.loc[0, "S_setup"] == pytest.approx(0.9)


def test_s_total_calculation():
    row = base_row(residual_beam_handled=0, beam_path_continuous=0)
    scored = score_labels(pd.DataFrame([row]))
    expected = 0.6 * 0.8 + 0.25 * 0.8 + 0.15 * 1.0
    assert scored.loc[0, "S_total"] == pytest.approx(expected)


def test_pass_fail_threshold_logic():
    pass_row = base_row(image_found=True, image_file_size_bytes=10, image_extension=".png")
    fail_row = base_row(
        run_id="run_002",
        laser_present=1,
        fundamental_1064_present=1,
        shg_532_present=0,
        sample_present=1,
        detector_present=1,
        filter_present=0,
        beam_path_continuous=1,
        component_order_valid=0,
        residual_beam_handled=0,
        label_consistency=1,
    )
    scored = score_labels(pd.DataFrame([pass_row, fail_row]))
    assert bool(scored.loc[0, "pass_fail"]) is True
    assert bool(scored.loc[1, "pass_fail"]) is False


def test_summary_by_method_aggregation():
    rows = [
        base_row(
            run_id="baseline_1",
            method_group="baseline_naive",
            shg_532_present=0,
            detector_present=0,
            label_source="example_dummy",
            annotation_status="example",
        ),
        base_row(
            run_id="baseline_2",
            method_group="baseline_naive",
            shg_532_present=0,
            filter_present=0,
            image_found=True,
            image_file_size_bytes=12,
            image_extension=".png",
        ),
        base_row(
            run_id="structured_1",
            method_group="structured_sciviz",
            image_found=True,
            image_file_size_bytes=13,
            image_extension=".png",
        ),
        base_row(
            run_id="structured_2",
            method_group="structured_sciviz",
            residual_beam_handled=1,
            image_found=True,
            image_file_size_bytes=14,
            image_extension=".png",
        ),
    ]
    scored = score_labels(pd.DataFrame(rows))
    summary = summary_by_method(scored)
    baseline = summary.loc[summary["method_group"] == "baseline_naive"].iloc[0]
    structured = summary.loc[summary["method_group"] == "structured_sciviz"].iloc[0]
    assert baseline["N"] == 2
    assert structured["N"] == 2
    assert baseline["mean_S_total"] < structured["mean_S_total"]
    assert baseline["n_images_found"] == 1
    assert baseline["n_images_missing"] == 1
    assert baseline["n_example_labels"] == 1
    assert structured["n_checked_manual_labels"] == 2
    assert structured["n_real_image_checked_labels"] == 2
    assert structured["n_manuscript_ready_rows"] == 2
    assert structured["interpretation_status"] == "checked_real_image_smoketest"


def test_bootstrap_function_returns_finite_ci_values():
    rows = [
        base_row(run_id="baseline_1", method_group="baseline_naive", shg_532_present=0, detector_present=0),
        base_row(run_id="baseline_2", method_group="baseline_naive", shg_532_present=0, filter_present=0),
        base_row(run_id="structured_1", method_group="structured_sciviz"),
        base_row(run_id="structured_2", method_group="structured_sciviz", residual_beam_handled=1),
    ]
    scored = score_labels(pd.DataFrame(rows))
    ci = compute_bootstrap_confidence_intervals(scored, n_resamples=100, seed=97)
    assert not ci.empty
    for column in ["estimate", "ci_lower", "ci_upper"]:
        assert ci[column].map(math.isfinite).all()


def test_manifest_jsonl_contains_required_fields(tmp_path):
    scored = score_labels(pd.DataFrame([base_row()]))
    output_path = tmp_path / "manifest.jsonl"
    write_manifest_jsonl(scored, output_path)
    records = [json.loads(line) for line in output_path.read_text(encoding="utf-8").splitlines()]
    assert len(records) == 1
    assert set(MANIFEST_COLUMNS).issubset(records[0].keys())


def test_non_binary_manual_labels_raise_clear_error():
    row = base_row(laser_present=2)
    df = pd.DataFrame([row])
    with pytest.raises(ValueError, match="Non-binary manual labels"):
        validate_binary_labels(df)
