# Manual Label QC Guide

Use this guide to prepare v97 real checked labels.

For each real image:

```text
label_source = manual_author
annotation_status = checked_manual
annotator_id = author_1
```

For rows not yet checked:

```text
annotation_status = draft_manual
```

For rows not usable:

```text
annotation_status = excluded
```

Only `checked_manual` plus `image_found = true` rows should be treated as preliminary benchmark evidence.

Only `manuscript_ready_row = true` rows should be considered eligible for manuscript insertion. This field is computed by the benchmark and is true only when:

```text
image_found = true
annotation_status = checked_manual
label_source in manual_author or manual_expert
evidence_status = real_image_checked_label
```

Do not use `label_source = manual_expert` unless a separate independent evaluator protocol is added. Do not invent labels automatically from image appearance.
