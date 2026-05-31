# Manuscript Insertion Readiness

v97 can be inserted into Paper 6 only if:

```text
ready_for_manuscript_insertion = true
```

This value is written to:

```text
outputs/tables/manuscript_readiness_report.csv
```

If readiness is false, do not report numerical differences in the manuscript.

If readiness is true, acceptable wording is still cautious:

> In a 10-image manually checked smoke test...

Do not overstate v97 as final benchmark evidence. Do not call it independent expert evaluation unless a separate independent evaluator protocol is added.

The safe claim template remains:

> Structured prompting improved the SHG setup plausibility score from X to Y across N generated schematics in a small-scale, manually annotated reproducibility benchmark.
