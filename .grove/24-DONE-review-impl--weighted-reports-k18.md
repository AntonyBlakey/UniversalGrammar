# weighted-reports-k18

**Reviews:** weighted-reports-k9

## Goal

Review the baseline and weighted reports. Check the arithmetic against the formula document, the formula document against the code, and the labels on each page.

## Context

- `urg/weighting.py`: the weight and relevance configurations, the corpus of listed observations, the scoring, the exclusions and the uncertainty counts.
- `urg/weighted_report.py`: the `baseline-report` and `weighted-report` artifacts, their dependency inputs, the three pages, the banners and `scores.json`.
- `urg/cli.py`: the `weighted-report` command.
- `docs/stages/weighted-report.md`: the formula document, the file formats and the rules for missing material.
- `docs/weights/illustrative-weights.json` and `docs/weights/illustrative-relevance.json`: the illustrative default files.
- `tests/test_weighted_report.py`: the tests over the two-book fixture and over synthetic corpora.
- The decision log in `.grove/09-DONE-impl--weighted-reports-k9.md` records the design choices and the real results.
- Run `task weighted-report` to see the artifacts in `data/artifacts/baseline-report/` and `data/artifacts/weighted-report/`. The command makes no model call.

## Contract

- The baseline gives each counted book an equal share. A longer chapter gives its book no more influence.
- Preference weights, relevance, extraction uncertainty and interpretation uncertainty are separate inputs and separate columns. The report never combines them into one score.
- Only the preference weights change a number.
- Illustrative weights carry a label that says they are not the human's preferences.
- Each page states that it reweights fixed patterns and names the discovery run.
- A weight change reuses the extractions, the analyses, the discovery run and the baseline report. The dependency records show the reuse.

## Done when

- The tests pass, and each contract item has a test or a recorded check.
- The review recomputes the prevalence, the exception prevalence and the book coverage of three real patterns by hand from `scores.json` and the discovery record. Include `p007` and `p001`, whose ranks move most.
- The review checks the real baseline denominators 108, 95 and 191.
- The review checks the real denominators 95.883, 90.5 and 191 under the illustrative weights.
- The review checks that each formula in the document matches the code, including the mean section weight and the default section weight.
- The review judges whether a count of direct supporting instances only is sound.
- The review records the effect of the ancestor fits that the count leaves out.
- The review checks each banner, column heading and comparison label on the three pages for wording that implies a confidence or quality score.
- The review checks the dependency records of the weighted reports `baa62702` and `ac4e3dc6`. The two records name the same upstream keys and differ only in the weight file.

## Notes

- The report reweights fixed patterns. A discovery run under other weights could find other patterns, and this slice does not test that.
- The relevance file is illustrative too. Its levels have no source in the human's judgement.

## Outcome

- 2026-11-18. Accepted with no material findings. The durable review is `docs/stages/weighted-report-review.md`; no integration leaf is needed.
- Independently reconstructed the real denominators and the prevalence, exception prevalence and coverage of `p001`, `p007` and `p005`. All match the saved scores. The review records the mean-section calculation, the source-only default-section check, and the quantified effect of all omitted ancestor fits.
- Inspected all three saved pages and both weighted dependency records. Their labels keep the four inputs distinct, and the changed weight file preserves the baseline and seven upstream keys.
- Relied on the recorded full `task check` result at corrections integration: ruff clean, pyright zero errors and 156 passing tests. This inspection ran no tests, builds, lint, format commands or model calls and changed no production or test code.
- Graph indexing was unavailable because another incompatible generation was active; direct source and artifact inspection supplied the review evidence.
