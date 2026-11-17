# extraction-probe-k22

**Integrates:** extraction-probe-k13

## Goal

Triage the findings in the extraction-probe review and settle what the prototype teaches the chapter-extraction stage.

## Context

- Read the findings from the commit for `extraction-probe-k13`, which reviews producer `extraction-probe-k4`.
- The prototype artifacts are `docs/probes/extraction-probe.md` and `docs/probes/chapter-selection.json`.

## Done when

- Each review finding has been verified against the artifact and classified against the existing contract and material-risk threshold.
- Any accepted issue has been addressed and verified; accepted trade-offs and rejected findings have their reasons recorded.
- The extraction lesson and the selected chapter evidence are consistent with the settled findings.

## Notes

This is a flat sibling serving the existing extraction acceptance. Findings are evidence to triage, not a mandatory repair list. Read them from the review's commit.

## Decisions (running log)

- **Verdicts outside F1.** The review found the three chapter ranges, their rationales and the SHA-256 values correct. No action follows from them.
- **F1 verified.** The lesson at `docs/probes/extraction-probe.md:44` allowed "sort by target page, or skip Design Note entries". PyMuPDF on the Crafting Interpreters PDF shows that sorting alone ends chapter 7 at index 121. Index 122 holds the chapter's design note, so that rule loses it.
- **F1 classified as a real issue in the written lesson.** The built stage is not affected. `urg/extraction.py` `_outline` already skips chapter-level entries whose title recurs deeper. The stored extraction records name "Statements and State" as the next entry.
- **F1 fixed in the lesson.** The lesson now requires both sorting and duplicate skipping, with the chapter 7 example. The recommendation states the next-chapter rule. The Selection section explains the JSON's "next level-1 entry" wording.
- **JSON wording kept as an accepted trade-off.** `urg/extraction.py` hashes each selection entry into the extraction identity. An edit to `docs/probes/chapter-selection.json` would invalidate the extraction and the model-derived results, and move evidence under pending reviews. The lesson discloses the filtering instead.
- **Test-coverage pointer.** `tests/test_chapter_extraction.py` has no test for duplicate outline entries. That belongs to the code review, so this leaf adds no work for it.
