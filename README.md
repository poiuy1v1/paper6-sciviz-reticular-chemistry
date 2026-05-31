# Paper 6 repository-ready reproducibility package (v109)

This repository-ready folder supports the Digital Discovery-targeted manuscript **A Provenance-Aware AI Workflow for Auditable Scientific Visualization in Reticular Chemistry**.

## Repository route selected in v109

**Primary route: GitHub + Zenodo.**

The working package should be maintained as a public GitHub repository and archived as a Zenodo release to mint a persistent DOI. The final identifiers are still placeholders and must be replaced after the repository is made public and a Zenodo release is created.

- Proposed GitHub repository: `https://github.com/[GitHub-username-or-org]/paper6-sciviz-reticular-chemistry`
- Proposed Zenodo record: `https://zenodo.org/records/[to-be-assigned]`
- Proposed DOI: `10.5281/zenodo.[to-be-assigned]`
- Proposed release tag: `v1.0.0-digital-discovery-submission`

## What this package demonstrates

This package provides a minimum reproducibility asset for the paper6 workflow: a ten-image SHG optical-layout smoke test with author-checked labels, image hashes, manifest records, summary tables, replay-oriented scoring scripts and tests. It instantiates the rubric/manifest/scoring workflow and should **not** be described as a large-scale benchmark, independent expert evaluation, publication-readiness measurement or general model-performance claim.

## Quick start

```bash
python -m pip install -r requirements.txt
python -m pytest -q
python src/run_benchmark.py --labels data/labels/labels.csv
```

Expected checks from v108/v109 QC:

- rows: 10;
- method groups: baseline_naive = 5, structured_sciviz = 5;
- images found: 10;
- missing images: 0;
- manually checked labels: 10;
- manuscript-ready rows: 10;
- pytest suite: expected to pass.

## Folder map

```text
data/images/                       benchmark images
data/labels/                       manual labels and templates
outputs/tables/                    benchmark CSV outputs
outputs/manifests/                 JSONL manifest records
outputs/figures/                   derived summary figures
src/                               scoring and manifest-building code
scripts/                           utility scripts
tests/                             pytest tests
docs/                              annotation and readiness documentation
metadata/                          manifests, checksums, deposition metadata
manuscript_reference/              manuscript/SI context files
editorial_package_v107/            cover-letter context files
```

## Licenses

Proposed licensing plan: MIT License for executable code; CC BY 4.0 for data, manifests, figures and documentation. Confirm this before public release.
