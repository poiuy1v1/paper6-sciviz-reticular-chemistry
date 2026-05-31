"""Create the v97 pending real-image label sheet."""

from __future__ import annotations

import argparse
import csv
from pathlib import Path


FIELDS = [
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
    "annotation_notes",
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
    "S_setup",
    "S_grammar",
    "S_label",
    "S_total",
    "pass_fail",
    "grammar_mode",
    "evidence_status",
    "manuscript_ready_row",
]


def expected_rows() -> list[dict[str, str]]:
    """Return the 10 v97 pending real-image rows with blank manual labels."""
    rows: list[dict[str, str]] = []
    for method in ["baseline_naive", "structured_sciviz"]:
        for index in range(1, 6):
            prefix = "baseline_naive" if method == "baseline_naive" else "structured_sciviz"
            row = {field: "" for field in FIELDS}
            row.update(
                {
                    "run_id": f"{prefix}_{index:03d}",
                    "spec_id": f"shg_real_{index:03d}",
                    "method_group": method,
                    "model_name": "manual_placeholder",
                    "model_version": "v97",
                    "seed": "1",
                    "prompt_hash": "NA",
                    "controlnet_manifest": "NA",
                    "image_path": f"data/images/{method}/{prefix}_spec_{index:03d}_seed001.png",
                    "label_source": "manual_author",
                    "annotation_status": "checked_manual",
                    "annotator_id": "author_1",
                    "annotation_notes": "Pending real manual labels. Fill all manual label columns with 0 or 1.",
                }
            )
            rows.append(row)
    return rows


def write_sheet(output_path: Path) -> Path:
    """Write the pending label sheet."""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(expected_rows())
    return output_path


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Create v97 pending real-image label sheet.")
    parser.add_argument(
        "--output",
        default=Path(__file__).resolve().parents[1] / "data" / "labels" / "labels_pending_real_images.csv",
        type=Path,
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    print(write_sheet(args.output))


if __name__ == "__main__":
    main()
