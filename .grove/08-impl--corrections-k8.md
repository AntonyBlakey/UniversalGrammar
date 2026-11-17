# corrections-k8


## Goal

Record corrections to interpretations, and regenerate only the derived results that each correction affects.

## Context

A correction creates a new interpretation version. It never overwrites evidence or an earlier version (ADR `evidence-before-interpretation`).

- **Inputs.** The interpretation versions. Correction records written by the human or a reviewer. Each record names its target interpretation and version, the change, its rationale and its author.
- **Outputs.** New interpretation versions, the correction history, the regenerated patterns and report, and a change summary that lists changed and reused artifacts.
- **Test seam.** A fixture correction moves an episode boundary. The tests check that extraction does not run, that the original version stays readable and that only the dependent derived results regenerate.

## Done when

- A correction can change an episode boundary, a label or a relationship, and it can add an alternative reading.
- The stage refuses a correction whose target version is not the current version.
- One substantive correction on the real analysis is recorded with its rationale. The correction comes from a review finding or from close reading.
- The change summary for that correction shows what changed in the derived results and what was reused.
- The last act of the session cuts `review-corrections`. The review checks the software and judges whether the demonstrated correction is faithful to its passages.

## Notes

- If derivation calls a model, a regenerated pattern set can differ in parts that the correction did not touch. Record which differences the correction caused and which the rerun caused.
