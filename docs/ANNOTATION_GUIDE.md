# Annotation Guide

Use this guide to fill the binary manual label columns in `data/labels/labels.csv`. Every manual label must be `0` or `1`.

Ambiguous cases should be marked conservatively as `0`. Add a short explanation in `annotation_notes`.

This is not independent expert review unless an independent evaluator protocol is added later.

## Binary Label Definitions

`laser_present`:
1 if a laser/source is clearly shown; otherwise 0.

`fundamental_1064_present`:
1 if 1064 nm or fundamental omega is clearly present; otherwise 0.

`shg_532_present`:
1 if 532 nm or 2omega output is clearly present; otherwise 0.

`sample_present`:
1 if a sample/object under measurement is clearly shown; otherwise 0.

`detector_present`:
1 if PMT/detector/camera/photodiode is clearly shown in detection path; otherwise 0.

`filter_present`:
1 if filter/BP/IF/band-pass/filtering element is clearly shown; otherwise 0.

`beam_path_continuous`:
1 if the optical beam path is visually continuous from source to sample to detector; otherwise 0.

`component_order_valid`:
1 if the component order is physically plausible, for example laser -> attenuation/polarization/focusing optics -> sample -> collection/filtering -> detector; otherwise 0.

`residual_beam_handled`:
1 if residual fundamental beam is blocked, dumped, rejected, filtered, or otherwise handled; otherwise 0.

`label_consistency`:
1 if labels such as 1064 nm, 532 nm, omega, 2omega, SHG, filter, and detector do not contradict each other; otherwise 0.

## Notes

- Mark ambiguous cases conservatively as `0`.
- Add the reason for ambiguous or excluded rows in `annotation_notes`.
- Keep `label_source = manual_author` unless a separate independent expert-rating protocol is added.
- Do not invent labels from images automatically.
- Only rows with `image_found = true`, `annotation_status = checked_manual`, and `manuscript_ready_row = true` are eligible for manuscript insertion.
