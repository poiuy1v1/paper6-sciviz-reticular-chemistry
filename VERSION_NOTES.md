# Version Notes

## Version Name

`v99_10image_checked_benchmark`

## Purpose

Create a self-contained 10-image manually checked smoke-test benchmark package from the v97 workflow and the v98.3 author-checked candidate image/label package.

## Created Folder

`paper6_codex_v99_10image_checked_benchmark/`

## Created ZIP

`paper6_codex_v99_10image_checked_benchmark.zip`

## Baseline and Input Source

- Baseline workflow copied from `paper6_codex_v97_10_real_checked_images/`.
- Images and labels copied from `paper6_benchmark_labels_v98_3_author_checked_candidate_package`.
- Label source file: `data/labels/labels_for_codex_v97_checked_manual_candidate.csv`.

## Main Implemented Modules

- `src/schema.py`
- `src/hash_utils.py`
- `src/load_labels.py`
- `src/score_setup.py`
- `src/bootstrap_ci.py`
- `src/build_manifest.py`
- `src/run_benchmark.py`
- `src/validate_images.py`
- `src/readiness.py`

## Outputs Generated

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

## Readiness Result

`ready_for_manuscript_insertion = true`

## Known Limitations

- This is a 10-image manually checked smoke-test benchmark, not a large-scale benchmark.
- This is not independent expert evaluation.
- Labels are treated as manual author annotations.
- No OCR, model training, SDXL, ControlNet, or external APIs are used.
- `S_grammar` remains a minimal proxy equal to `S_setup`.
- Results should be reported cautiously as a small reproducibility smoke test.


## v109 RepositoryDepositionAndDASInsertion_QC

Selected the GitHub + Zenodo deposition route, added DOI/URL placeholders, updated Data/Code Availability language, refreshed CITATION.cff, added license recommendation files, and created deposition metadata templates. No v99 scores or image labels were changed.
