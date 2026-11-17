# chapter-extraction-k23

## Goal

Triage the findings in `chapter-extraction-k14` and integrate the accepted work
against the chapter-extraction contract.

## Context

Read the findings and inspection evidence from the committed review
`chapter-extraction-k14`, which reviews producer `chapter-extraction-k5`.
The review's source coordinates refer to its parent `da663343`.
The contract and recorded corpus checks are in the review and
`docs/stages/chapter-extraction.md`.

This is a flat sibling under the existing brief, immediately before the next
live review, so integration consumes the findings before other work can move
their source coordinates. It needs no additional context boundary.

## Done when

- Each finding is verified and classified against agreed acceptance and material
  risk; rejected findings and accepted trade-offs have explicit reasons.
- Accepted repairs and their necessary regression coverage are complete, with
  the appropriate project checks run and their results recorded.
- The source-faithfulness evidence and stage notes remain accurate for any
  changed extraction behavior; any necessary corpus rerun and render inspection
  are completed and recorded.

## Decisions (running log)

- Finding 1 (failed checks missing from the defect list) is a real issue. The
  contract says that each defect the checks find is in the defect list. An
  unresolved anchor and a representative page that fails only at the render
  resolution gave no defect. Repair: a failed representative page now adds a
  `render-mismatch` defect, and each unresolved evidence item adds an
  `unresolved-anchor` defect. The check entries name their defect IDs. The
  `render-mismatch` defect stays separate from an `invisible-text` defect on the
  same lines, because the two defects record two checks.
- Finding 2 (render fails after the PDF moves) is a real issue. The reuse path
  promises that a moved file with the same content keeps its extraction, but
  `render_anchor` opened only the recorded location. Repair: the stored record
  keeps its historical location, so reuse stays immutable. `locate_document`
  first tries the recorded location. When that location does not hold the same
  SHA-256, it resolves the current location through the latest source manifest.
  The `render-anchor` command and the pattern report pass the store.
- `urg/weighting.py` needs no change. Its chapter-level defect filter selects
  defects with no evidence and no page, and both new kinds carry both.

## Results

- Regression tests: the code-page render check gives a `render-mismatch`
  defect, a failure only at the render resolution gives a defect, an unresolved
  anchor gives a defect, and a reused extraction renders after its PDF moves.
- `task check`: ruff passes, the format check passes, pyright reports 0 errors,
  and pytest reports 125 passed.
- `task chapter-extraction` exits 0. The run report is `573f4c2a`. The records
  are 6IQTDYAW `a632b030`, H3MVK7J5 `b2b173de` and PZZBPXX9 `6c2ee550`.
  Anchors resolve 711/711, 406/406 and 1245/1245. All boundary checks and all
  representative-page checks pass. No new defect kind appears, and the defect
  counts match the stage notes.
- Render inspection: `urg render-anchor` renders the PFPL inference rule
  H3MVK7J5:e0010 with its bar and label (5.1a), and the Crafting Interpreters
  figure 6IQTDYAW:e0006 in full.
