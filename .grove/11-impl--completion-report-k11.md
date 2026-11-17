# completion-report-k11


## Goal

Reproduce the pipeline from a clean data directory, and write the milestone completion report.

## Context

The section "Working instructions and completion report" of `docs/milestones/vertical-slice.md` lists the contents of the report. The report must not fabricate a chapter analysis, a file's availability or a successful run.

- **Inputs.** The pipeline, the real inputs and the artifacts of every earlier leaf.
- **Outputs.** A completion report in `docs/milestones/`.

## Done when

- The reproduction commands in the report run from a clean data directory, and the session records that run.
- The report covers each item that the milestone document lists:
  - what was implemented and where
  - the commands or workflow entry points that reproduce the milestone
  - the three books and chapters
  - examples that link candidate structures to source evidence
  - the demonstrated correction and its downstream effects
  - the comparison of the equal-book baseline with the supplied weights
  - the evidence of interruption recovery and reuse
  - the remaining limitations of extraction, representation and integration
  - the next smallest step, justified by the observed cases
- The report separates implemented behaviour from unverified integration.
- The last act of the session cuts `review-completion-report`. The review checks each claim of the report against the artifacts.
