# Real Image Ingestion Checklist

Use this checklist before interpreting v97 outputs.

1. Place all 10 expected image files in `data/images/baseline_naive/` and `data/images/structured_sciviz/`.
2. Confirm every `image_path` in `data/labels/labels.csv` is relative to the v97 folder.
3. Use supported extensions: `.png`, `.jpg`, `.jpeg`, or `.webp`.
4. Fill manual labels with binary `0` or `1` values only.
5. Set `label_source = manual_author`.
6. Set `annotation_status = checked_manual` only after second-pass checking.
7. Run `python src/run_benchmark.py --labels data/labels/labels.csv`.
8. Open `outputs/tables/image_inventory.csv`.
9. Confirm all 10 rows have `image_found = true`.
10. Confirm all 10 rows have `image_file_size_bytes > 0`.
11. Check `outputs/tables/manuscript_readiness_report.csv`.

The run is eligible for cautious manuscript insertion only if `ready_for_manuscript_insertion = true`.
