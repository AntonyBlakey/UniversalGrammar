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
