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

## Decisions (running log)

- 2026-11-18. The reproduction runs in `reproductions/2026-11-18/`, with its store in `data/` under that directory. Version control excludes `reproductions/`, as it excludes `data/`, because the store holds data from the personal library. The real store in `data/` stays as it is, so the artifacts that earlier leaves cite remain.
- 2026-11-18. `scripts/reproduction-transcript.sh` records the run. It follows `scripts/resumability-transcript.sh`: a shim named `claude` counts each model call. R1 runs `task pipeline` with the real model. When a stage fails, R1 runs the later stages one at a time. R2 runs every stage again and refuses each model call, so it shows the restart on the clean store.
- 2026-11-18. A clean run calls the model for each analysis, so it gets new interpretation ids. Correction `c001` names an interpretation of the analysis from leaf `corrections-k8`. The corrections stage therefore refuses it in any clean run. The report states this as the main gap of integration, and it does not present the refusal as a success.
- **Extraction reads the latest source manifest.** The first clean run failed at chapter-extraction. The selection names manifest `eccb9a1d…`, which an older catalogue-manifest code version wrote, and the clean store held only `8d58abdc…`. The stage now reads the latest manifest and records its key in the run report. The selection's key stays as the probe's provenance. A pinned upstream artifact key breaks on each catalogue-code change. Each book's identity is its source identity and its file SHA-256, and the stage still checks both. Consequence: the change to `urg/extraction.py` makes the outputs in `data/` of every stage that imports it stale, so the next run on `data/` calls the model again.
- **The clean reproduction passed with the gap stated.** The second run built 20 artifacts with 4 model calls. The restart reused each one with 0 model calls. Corrections refused `c001`, as the third entry expected. The report cites the reproduction store for the pipeline and the reuse, and it cites `data/` and `docs/resumability-transcript.txt` for the correction and the recovery claims.
- **The next step proposed is a correction target by evidence.** The new analysis holds episode `i020` over elements `e0051` to `e0066`, the same span that `c001` corrects. A target named by kind and first element finds it, and the current identifier cannot. The report names this step and gives its case. This leaf did not take the step, because it changes the corrections format and needs its own review.
- **A review leaf follows.** This leaf changed `urg/extraction.py`, added a script and wrote the report. A review checks the code change, the reproduction and each figure in the report against the stores.
