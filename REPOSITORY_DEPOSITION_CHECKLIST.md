# Repository deposition checklist (v109)

Recommended route: **GitHub + Zenodo**.

## Before public release

- [ ] Confirm repository name: `paper6-sciviz-reticular-chemistry`.
- [ ] Confirm owner/organization: `[GitHub-username-or-org]`.
- [ ] Confirm author metadata and ORCID.
- [ ] Confirm license split: MIT for code; CC BY 4.0 for data/docs/figures/manifests.
- [ ] Remove caches and temporary files.
- [ ] Run `python -m pytest -q`.
- [ ] Run `python src/run_benchmark.py --labels data/labels/labels.csv`.
- [ ] Regenerate `metadata/file_inventory.csv` and `metadata/SHA256SUMS.txt`.
- [ ] Check that `DATA_PACKAGE_MANIFEST.json`, `CITATION.cff` and README all use the same title/version.

## GitHub release

- [ ] Create public GitHub repository: `https://github.com/[GitHub-username-or-org]/paper6-sciviz-reticular-chemistry`.
- [ ] Push the repository-ready folder.
- [ ] Create release tag: `v1.0.0-digital-discovery-submission`.
- [ ] Attach repository-ready zip if needed.
- [ ] Confirm GitHub release page is public.

## Zenodo release

- [ ] Enable Zenodo for the GitHub repository.
- [ ] Archive the GitHub release.
- [ ] Record Zenodo record URL: `https://zenodo.org/records/[to-be-assigned]`.
- [ ] Record DOI: `10.5281/zenodo.[to-be-assigned]`.
- [ ] Replace all placeholders in manuscript, SI, cover letter, README, `CITATION.cff` and metadata files.

## Digital Discovery submission

- [ ] Insert final DOI into Data Availability.
- [ ] Insert final repository URL and DOI into Code Availability.
- [ ] Insert final repository link into the cover letter.
- [ ] Include repository access information for reviewers.
- [ ] Confirm LLM input/output logs, model identifiers and generation dates are documented where applicable.
