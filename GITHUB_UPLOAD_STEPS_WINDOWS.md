# Windows GitHub upload steps for `paper6-github`

This folder is prepared so that you can unzip it directly to `D:\paper6-github` and push it to GitHub.

## 1. Create the GitHub repository

Create a public GitHub repository named:

```text
paper6-sciviz-reticular-chemistry
```

Recommended GitHub settings:

```text
Visibility: Public
README: do not add
.gitignore: do not add
License: do not add
```

This package already contains `README.md`, `.gitignore`, `CITATION.cff`, and license files.

## 2. Push from Windows PowerShell

Open PowerShell and run:

```powershell
cd D:\paper6-github
git init
git branch -M main
git add .
git commit -m "Initial Digital Discovery reproducibility package"
git remote add origin https://github.com/YOUR_USERNAME/paper6-sciviz-reticular-chemistry.git
git push -u origin main
```

Replace `YOUR_USERNAME` with your GitHub username.

## 3. Create a GitHub release

Recommended release tag:

```text
v1.0.0-digital-discovery-submission
```

Recommended release title:

```text
v1.0.0 Digital Discovery submission reproducibility package
```

Recommended release description:

```text
This release contains the repository-ready reproducibility package for the manuscript "A Provenance-Aware AI Workflow for Auditable Scientific Visualization in Reticular Chemistry". It includes the v99 ten-image SHG optical-layout smoke-test dataset, author-checked labels, scoring scripts, manifest records, SHA256 checksums, and documentation. The package is provided as a minimum reproducibility asset rather than as a large-scale benchmark or general model-performance claim.
```

## 4. Connect GitHub to Zenodo

After the repository is public and the release is published, connect the repo in Zenodo's GitHub integration. Zenodo will archive the release and mint a DOI.

## 5. Send ChatGPT two values for v110

After Zenodo mints the DOI, send:

```text
GitHub repository URL
Zenodo DOI
```

Then v110 can backfill the DOI and repository metadata into the manuscript, SI, cover letter, `CITATION.cff`, and manifest.
