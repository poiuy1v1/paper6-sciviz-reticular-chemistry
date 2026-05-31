# QC Report

## Source

- Baseline workflow: `paper6_codex_v97_10_real_checked_images/`
- Image/label source: `paper6_benchmark_labels_v98_3_author_checked_candidate_package`
- Label file copied into v99: `labels_for_codex_v97_checked_manual_candidate.csv`
- Source status: v98.3 author-checked candidate package

## Tests

Pass.

Command:

```powershell
$env:PATH="C:\Users\win\.cache\codex-runtimes\codex-primary-runtime\dependencies\python;" + $env:PATH; python -m pytest -q
```

Result: `17 passed in 1.77s`.

## Benchmark Run

Pass.

Command:

```powershell
$env:PATH="C:\Users\win\.cache\codex-runtimes\codex-primary-runtime\dependencies\python;" + $env:PATH; python src/run_benchmark.py --labels data/labels/labels.csv
```

Result: completed successfully with `interpretation_status: manuscript_ready_smoketest`.

## Benchmark Results

- Row count: 10
- Method groups detected: `baseline_naive`, `structured_sciviz`
- `n_images_found`: 10
- `n_images_missing`: 0
- `n_checked_manual`: 10
- `n_manuscript_ready_rows`: 10
- `ready_for_manuscript_insertion`: true

## Label and Evidence Counts

- Rows by `label_source`: `manual_author` = 10
- Rows by `annotation_status`: `checked_manual` = 10
- Rows by `evidence_status`: `real_image_checked_label` = 10

## summary_by_method Values

`baseline_naive`:

- N = 5
- mean_S_setup = 0.5
- median_S_setup = 0.5
- std_S_setup = 0.1
- mean_S_total = 0.545
- median_S_total = 0.49
- std_S_total = 0.10828203913853861
- pass_rate = 0.0
- n_images_found = 5
- n_images_missing = 0
- n_checked_manual_labels = 5
- n_real_image_checked_labels = 5
- n_manuscript_ready_rows = 5
- interpretation_status = `manuscript_ready_smoketest`

`structured_sciviz`:

- N = 5
- mean_S_setup = 1.0
- median_S_setup = 1.0
- std_S_setup = 0.0
- mean_S_total = 1.0
- median_S_total = 1.0
- std_S_total = 0.0
- pass_rate = 1.0
- n_images_found = 5
- n_images_missing = 0
- n_checked_manual_labels = 5
- n_real_image_checked_labels = 5
- n_manuscript_ready_rows = 5
- interpretation_status = `manuscript_ready_smoketest`

## Output Files

All expected output files were created, including:

- `outputs/tables/benchmark_results.csv`
- `outputs/tables/summary_by_method.csv`
- `outputs/tables/bootstrap_confidence_intervals.csv`
- `outputs/tables/missing_images_report.csv`
- `outputs/tables/annotation_status_summary.csv`
- `outputs/tables/evidence_status_summary.csv`
- `outputs/tables/image_inventory.csv`
- `outputs/tables/manuscript_readiness_report.csv`
- `outputs/manifests/manifest.jsonl`
- `outputs/figures/summary_barplot.png`
- `outputs/figures/score_distribution.png`
- `outputs/figures/image_availability_barplot.png`
- `outputs/figures/manuscript_readiness_barplot.png`

## ZIP and Cleanup

- ZIP archive created: `D:\paper-6-codex\paper6_codex_v99_10image_checked_benchmark.zip`
- ZIP contains full folder root: yes
- PNG images in ZIP: 10
- Required files missing from ZIP: none
- Cache/transient files removed: yes
- Transient entries found in ZIP: none

## Scientific Interpretation

This is a 10-image manually checked smoke-test benchmark. It is not a large-scale benchmark. It is not independent expert evaluation. Results should only be reported cautiously as a small reproducibility smoke test.
