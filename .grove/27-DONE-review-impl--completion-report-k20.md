# completion-report-k20

**Reviews:** completion-report-k11

## Goal

Review the completion report of the vertical slice. Check the change to chapter extraction, the reproduction script and each figure that the report cites.

## Context

- `docs/milestones/vertical-slice-completion.md`: the report. It answers the nine items of `docs/milestones/vertical-slice.md`.
- `docs/milestones/vertical-slice-reproduction.txt`: the transcript of the clean run. `scripts/reproduction-transcript.sh` records it.
- `reproductions/2026-11-18/data/`: the store of the clean run. Version control excludes it.
- `data/` and `docs/resumability-transcript.txt`: the evidence for the correction and the recovery claims.
- `urg/extraction.py`: `run_extraction` now reads the latest source manifest, not the manifest that the chapter selection names.
- `tests/test_chapter_extraction.py`: two new tests for that rule.
- `docs/stages/chapter-extraction.md`: the Reuse section states the rule.
- The decision log in `.grove/11-DONE-impl--completion-report-k11.md`.

## Done when

- The tests pass.
- The review judges whether the latest manifest is the right input for extraction. Include a store that holds two manifests from two code versions.
- The review breaks the new rule once and checks that a test fails.
- The review checks each artifact key, count and rank in the report against the store that the report names.
- The review follows the chain of section 4 from pattern `p013` to the render of element `e0072`.
- The review states whether the report answers each of the nine items, and whether it separates implemented behaviour from unverified integration.
- The review judges whether the next step that the report proposes follows from the evidence.

## Notes

- A rerun of `scripts/reproduction-transcript.sh` makes four model calls. It needs a directory that does not exist, and Zotero must be closed.

## Decisions (running log)

The review follows the inspection-only kind procedure. It reads source, committed changes and stored evidence; it does not run the tests, mutate code or repeat model calls. The task's requested execution and mutation checks remain integration verification work, rather than being reported as passed.

The clean-store counts, sampled ranks, historical correction summary and the p013-to-e0072 evidence chain agree with the stored artifacts. The report's closure claims and its links to the subsequently replaced recovery evidence require reconciliation. The latest-manifest rule is appropriate for locating an unchanged selected PDF, provided resolution checks the full library/item identity. Findings and the nine-item assessment are in docs/milestones/vertical-slice-completion-review.md.

The actionable findings earn one flat sibling integration, following completion-report-k20 immediately. Its charter names this review rather than copying its findings, so integration can independently triage them.
