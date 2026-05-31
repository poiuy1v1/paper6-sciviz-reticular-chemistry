# Data Dictionary

## `data/labels/labels.csv` and `outputs/tables/benchmark_results.csv`

Core fields:

- `run_id`: unique image-generation/scoring run identifier.
- `spec_id`: prompt/specification identifier.
- `method_group`: `baseline_naive` or `structured_sciviz`.
- `model_name`, `model_version`, `seed`, `prompt_hash`, `controlnet_manifest`: generation and provenance fields.
- `image_path`: path to the corresponding PNG image.
- `artifact_hash`: SHA256 hash of image bytes.
- `image_found`, `image_file_size_bytes`, `image_extension`: file validation fields.
- `label_source`: source of binary labels; here `manual_author`.
- `annotation_status`: label QC status; here `checked_manual`.
- `annotator_id`: anonymized/manual annotator identifier.
- `annotation_notes`: free-text label notes.
- `laser_present`, `fundamental_1064_present`, `shg_532_present`, `sample_present`, `detector_present`, `filter_present`, `beam_path_continuous`, `component_order_valid`, `residual_beam_handled`, `label_consistency`: binary SHG optical-layout rubric items.
- `S_setup`, `S_grammar`, `S_label`, `S_total`: scoring fields.
- `pass_fail`: gate result.
- `evidence_status`: evidence/label provenance status.
- `manuscript_ready_row`: row-level readiness flag.

## `outputs/tables/summary_by_method.csv`

Contains method-group-level counts, score summaries and pass rates.

## `outputs/tables/bootstrap_confidence_intervals.csv`

Contains bootstrap confidence intervals for summary metrics.

## `outputs/manifests/manifest.jsonl`

Line-delimited JSON manifest records for reproducibility/audit use.
