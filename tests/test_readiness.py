from __future__ import annotations

import sys
from pathlib import Path

import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[1]
SRC_DIR = PROJECT_ROOT / "src"
sys.path.insert(0, str(SRC_DIR))

from readiness import compute_readiness_report
from score_setup import score_labels


def base_row(index: int, method_group: str, **overrides):
    prefix = method_group
    row = {
        "run_id": f"{prefix}_{index:03d}",
        "spec_id": f"shg_real_{index:03d}",
        "method_group": method_group,
        "model_name": "manual_placeholder",
        "model_version": "v97",
        "seed": 1,
        "prompt_hash": "NA",
        "controlnet_manifest": "NA",
        "image_path": f"data/images/{method_group}/{prefix}_spec_{index:03d}_seed001.png",
        "artifact_hash": "abc123",
        "image_found": True,
        "image_file_size_bytes": 100,
        "image_extension": ".png",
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


def ten_ready_rows():
    rows = []
    for method in ["baseline_naive", "structured_sciviz"]:
        for index in range(1, 6):
            rows.append(base_row(index, method))
    return rows


def test_readiness_report_returns_false_when_images_are_missing():
    rows = ten_ready_rows()
    rows[0]["image_found"] = False
    rows[0]["image_file_size_bytes"] = 0
    rows[0]["image_extension"] = ""
    scored = score_labels(pd.DataFrame(rows))
    report = compute_readiness_report(scored)
    assert bool(report.loc[0, "ready_for_manuscript_insertion"]) is False
    assert int(report.loc[0, "n_images_missing"]) == 1
    assert int(report.loc[0, "n_manuscript_ready_rows"]) == 9


def test_readiness_report_returns_true_when_10_checked_rows_and_10_found_images_exist():
    scored = score_labels(pd.DataFrame(ten_ready_rows()))
    report = compute_readiness_report(scored)
    assert bool(report.loc[0, "ready_for_manuscript_insertion"]) is True
    assert int(report.loc[0, "n_rows"]) == 10
    assert int(report.loc[0, "n_images_found"]) == 10
    assert int(report.loc[0, "n_manuscript_ready_rows"]) == 10
    assert bool(report.loc[0, "both_method_groups_present"]) is True
    assert bool(report.loc[0, "each_method_group_has_exactly_5_rows"]) is True
