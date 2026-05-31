# v97 Limitations

v97 is a 10-image real checked manual-label smoke-test workflow. It is not final benchmark evidence unless `ready_for_manuscript_insertion = true`.

Known limitations:

- If the expected 10 images are absent, outputs are workflow-only.
- The included runnable `labels.csv` uses conservative example placeholder labels unless replaced by real manual labels.
- Manual labels are author annotations unless a separate independent expert-rating protocol is added.
- No OCR is used.
- No model is trained.
- SDXL and ControlNet are not run.
- External APIs are not called.
- `S_grammar` is a minimal proxy equal to `S_setup`.
- The workflow does not support claims about speed-up, publication-ready rate, or latent-variance preservation.
- A 10-image smoke test is preliminary and not a final benchmark.

For stronger evidence, v98 should scale to 30-50 real checked images.
