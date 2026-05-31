# Real Image Placement Guide

Place the 10 real SHG setup schematic images in the method-specific image folders before running the v97 smoke test.

Put baseline images here:

```text
data/images/baseline_naive/
```

Put structured images here:

```text
data/images/structured_sciviz/
```

Use exactly these names for v97 if possible:

```text
data/images/baseline_naive/baseline_naive_spec_001_seed001.png
data/images/baseline_naive/baseline_naive_spec_002_seed001.png
data/images/baseline_naive/baseline_naive_spec_003_seed001.png
data/images/baseline_naive/baseline_naive_spec_004_seed001.png
data/images/baseline_naive/baseline_naive_spec_005_seed001.png
data/images/structured_sciviz/structured_sciviz_spec_001_seed001.png
data/images/structured_sciviz/structured_sciviz_spec_002_seed001.png
data/images/structured_sciviz/structured_sciviz_spec_003_seed001.png
data/images/structured_sciviz/structured_sciviz_spec_004_seed001.png
data/images/structured_sciviz/structured_sciviz_spec_005_seed001.png
```

The `image_path` column in `labels.csv` should use these relative paths.

Supported image extensions:

```text
.png
.jpg
.jpeg
.webp
```

v97 does not decode image contents and does not use OCR. It only checks whether the path exists, hashes file bytes, records file size, and records the lower-case extension.

If an image path exists, v97 sets `image_found = true`, hashes image bytes, records `image_file_size_bytes`, and records `image_extension`.

If an image path does not exist, v97 does not fail. It computes a placeholder hash from `run_id`, `spec_id`, `method_group`, and `seed`, sets `image_found = false`, sets `image_file_size_bytes = 0`, sets `image_extension = ""`, and records the row in `outputs/tables/missing_images_report.csv`.
