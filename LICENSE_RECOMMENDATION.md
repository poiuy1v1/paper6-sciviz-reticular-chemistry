# License recommendation for v109 deposition

Recommended split-license approach:

- **Code**: MIT License.
- **Data, documentation, manifests and figures**: Creative Commons Attribution 4.0 International (CC BY 4.0), unless the target journal or author team requires a different option.

Rationale:

- MIT keeps the executable scoring/manifest scripts reusable and simple for reviewers.
- CC BY 4.0 is consistent with broad reuse of small benchmark data, figure assets, documentation and manifest records.
- Final release should include both `LICENSE-CODE-MIT.txt` and `LICENSE-DATA-CC-BY-4.0.txt`, and the `CITATION.cff` metadata should point to the final Zenodo DOI.

Before public release, confirm that all figure assets can be released under the selected license and that any journal-specific policy on AI-generated or AI-assisted images is satisfied.
