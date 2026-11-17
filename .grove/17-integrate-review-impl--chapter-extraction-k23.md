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
