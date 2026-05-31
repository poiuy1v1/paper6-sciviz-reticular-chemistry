# v97 10-Image Checklist

## Expected Baseline Images

- `data/images/baseline_naive/baseline_naive_spec_001_seed001.png`
- `data/images/baseline_naive/baseline_naive_spec_002_seed001.png`
- `data/images/baseline_naive/baseline_naive_spec_003_seed001.png`
- `data/images/baseline_naive/baseline_naive_spec_004_seed001.png`
- `data/images/baseline_naive/baseline_naive_spec_005_seed001.png`

## Expected Structured Images

- `data/images/structured_sciviz/structured_sciviz_spec_001_seed001.png`
- `data/images/structured_sciviz/structured_sciviz_spec_002_seed001.png`
- `data/images/structured_sciviz/structured_sciviz_spec_003_seed001.png`
- `data/images/structured_sciviz/structured_sciviz_spec_004_seed001.png`
- `data/images/structured_sciviz/structured_sciviz_spec_005_seed001.png`

## labels.csv Completion

- 10 rows total.
- 5 `baseline_naive` rows.
- 5 `structured_sciviz` rows.
- All manual label columns are binary `0` or `1`.
- `label_source = manual_author` unless a separate expert protocol is added.
- `annotator_id` is anonymized, for example `author_1`.
- Ambiguities are documented in `annotation_notes`.

## checked_manual Status

- All 10 rows have `annotation_status = checked_manual`.
- Rows not checked remain `draft_manual`.
- Rows not usable are marked `excluded`.

## Image Found

- All 10 rows have `image_found = true`.
- All 10 rows have `image_file_size_bytes > 0`.
- Missing images are resolved before manuscript use.

## Manifest and Hash Creation

- `outputs/manifests/manifest.jsonl` exists.
- Every manifest line is valid JSON.
- Every row has an `artifact_hash`.
- Real images are hashed from file bytes.

## Manuscript Insertion

- `outputs/tables/manuscript_readiness_report.csv` exists.
- `ready_for_manuscript_insertion = true`.
- If readiness is false, do not report numerical differences in the manuscript.
