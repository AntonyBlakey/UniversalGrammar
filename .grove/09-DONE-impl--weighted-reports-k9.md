# weighted-reports-k9


## Goal

Generate an equal-book baseline pattern report. Compare it with a report under a supplied configuration of book and section weights.

## Context

This milestone reweights a fixed set of discovered patterns. It does not show what a discovery run under other weights would find (ADR `weights-and-uncertainty`).

- **Inputs.** The patterns of one discovery run. A weight configuration file of preference weights for books and sections. Relevance assessments, in a separate input. The uncertainty fields of the evidence and the interpretations.
- **Outputs.** A baseline report, a weighted report and a comparison. A document that states the aggregation formula, the normalisation, the denominators and the handling of missing or unanalysed material.
- **Test seam.** The report stage runs over fixture patterns and weights. The tests check the weighting arithmetic.

## Done when

- In the equal-book baseline, each analysed book has the same total influence. A test shows that a longer chapter does not give its book more influence.
- Preference weights, relevance assessments, extraction uncertainty and interpretation uncertainty appear as separate inputs and separate columns. No report combines them into one score.
- If the human has not supplied preferences, the weighted report uses an illustrative configuration. The report labels it as illustrative and does not call its values the human's preferences.
- Each report states that it reweights fixed patterns and is not a discovery run. It cites the discovery run that it reweights.
- A change to the weights reuses extraction, analysis and discovery, and the dependency records show that reuse.
- The last act of the session cuts `review-weighted-reports`. The review checks the arithmetic, the formula document and the labels.

## Decisions (running log)

- 2026-11-17. The stage writes two research artifacts. The `baseline-report` artifact holds the equal-book baseline. The `weighted-report` artifact holds the weighted report and the comparison. The weight file is an input of the weighted report only, so a weight change reuses the baseline.
- 2026-11-17. The new code lives in `urg/weighting.py` and `urg/weighted_report.py`. The stage does not edit `urg/analysis.py`, `urg/store.py`, `urg/model.py`, `urg/extraction.py` or `urg/discovery.py`. The code version of an artifact hashes its module closure, so an edit there would rekey the upstream artifacts.
- 2026-11-17. The unit of a book is its listed observations: the inventory entries in the layers `structure-section` and `interpretation`. Each book first becomes a fraction of its own listed observations, and the book shares then combine the fractions. A longer chapter therefore gives its book no more influence.
- 2026-11-17. Only the observations that a pattern cites directly as supporting instances count. Discovery also lets a section fit a pattern through an ancestor section. The report does not count such indirect fits, because the fit is not a citation.
- 2026-11-17. The weight of an interpretation is the mean section weight of the sections that hold its evidence. An interpretation without a located section takes the default section weight.
- 2026-11-17. Relevance assessments, extraction uncertainty and interpretation uncertainty never enter a number. Each has its own column of counts. The pages and the scores never use the words "confidence" or "quality".
- 2026-11-17. The human supplied no preferences. The default files `docs/weights/illustrative-weights.json` and `docs/weights/illustrative-relevance.json` have the status `illustrative`. Each page that uses them says that the weights are not the human's preferences.
- 2026-11-17. A book with a zero book weight, or with no listed observation of positive weight, leaves the count. The report states the reason and renormalises the other shares. The stage refuses weights that exclude every book.
- 2026-11-17. Result on the real data. Baseline `c64eeb11…` and weighted report `baa62702…` reuse 7 upstream artifacts: discovery `801dacaa…`, three extractions and three analyses. A second weight file built only weighted report `ac4e3dc6…` and reused the baseline and the same 7 upstream artifacts.
