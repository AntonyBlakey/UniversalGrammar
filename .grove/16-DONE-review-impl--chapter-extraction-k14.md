# chapter-extraction-k14

**Reviews:** chapter-extraction-k5

## Goal

Review the chapter-extraction stage, and compare sampled evidence with the rendered pages.

## Context

- `urg/extraction.py`: the stage, its checks, reuse and failure isolation, and `render_anchor`.
- `urg/chapter_layout.py`: page reading, labels, furniture, rules, figures, elements, sections, relationships and the ink check.
- `urg/cli.py`: the `chapter-extraction` and `render-anchor` commands.
- `tests/test_chapter_extraction.py`: the tests over a generated fixture PDF.
- `docs/stages/chapter-extraction.md`: the stage notes, the results on the three books and the known limitations.
- Run `task chapter-extraction` to produce the artifacts in `data/artifacts/chapter-extraction/`. Version control excludes `data/`.

## Contract

- The PDF page index and the printed page label are separate fields. Each label records its method.
- A recorded check compares each chapter boundary with the rendered pages.
- A recorded check compares the first page, the last page, a code page and a figure page with their renders. A chapter without a figure page says so.
- Each defect that the checks find is in the defect list.
- An anchor can produce a render of its page region.
- A rerun with unchanged inputs reuses each extraction. A change to one book's configuration invalidates only that book.
- A failure in one book does not stop the others. The run report records the failure.
- Each record states that it covers one chapter.

## Done when

- The tests pass, and each contract item has a test or a recorded check.
- For each book, ten sampled evidence items match their rendered page regions.
- For each book, sampled headings, code blocks, figures, captions and inference rules match the rendered pages.
- Each defect in a sample of the defect list matches a real problem on the rendered page.

## Notes

- Use `uv run urg render-anchor <item key> <evidence ID> --output <file>.png` for each sampled item. Use page indexes from 0.
- Look hard at three cases. The margin notes of Crafting Interpreters become paragraphs. PFPL rules near the foot of a page depend on the furniture test. The Regex Cookbook running foot carries the page label.

## Review findings

Two findings meet the acceptance/material-risk threshold. Both are derived from
source inspection; neither adverse condition was executed in this inspection-only
session. The existing three-book artifacts pass their recorded checks.

1. **P2 — Failed checks do not all enter the defect list.**
   `urg/extraction.py:646` assigns `_anchor_check`'s result, then immediately
   finalizes `defects` at `urg/extraction.py:648`. The unresolved evidence IDs
   returned at `urg/extraction.py:458` never produce a defect. Thus an extraction
   with any unresolved anchor records `checks.anchor_resolution.passed = false`
   but no corresponding defect; a consumer of the advertised defect list misses
   the damaged anchor. The representative-page loop has the same omission at
   `urg/extraction.py:634`: it computes failure at `render_dpi` (110 by default)
   without adding defects. Only the separate all-page check at `check_dpi` (72 by
   default, `urg/extraction.py:577`) registers its findings, so a problem found
   only at the representative resolution is lost from the list. This violates
   the producer's explicit acceptance condition and the stage notes' promise
   that a failed check adds a defect. Existing tests cover invisible-text defects
   from the all-page check and successful anchor resolution, but do not cover
   unresolved anchors or a representative-only failure. Integration should
   verify those failure cases and ensure each discovered problem is represented
   with its page/evidence in the defect list.

2. **P2 — Reuse after a source-file move leaves anchors tied to the old path.**
   `urg/extraction.py:188` explicitly promises that the same content at a new
   location keeps its extraction. `urg/extraction.py:787` resolves and hashes the
   current manifest's path, but the reuse return at `urg/extraction.py:798`
   returns the old immutable payload, whose `source.document.location` was
   captured at `urg/extraction.py:667`. `render_anchor` then opens only that
   captured location at `urg/extraction.py:908`; it raises at
   `urg/extraction.py:910` when the old file is absent, even though the latest
   manifest resolves an identical file and the extraction run has succeeded.
   Failure case: extract a book; move its PDF; refresh the manifest with the
   same attachment key and SHA-256 and the new path; rerun extraction; request
   any anchor render. Reuse succeeds but rendering fails. This breaks the anchor
   inspection contract in the very relocation case the dependency design
   supports. Existing tests cover a missing document, not successful relocation
   followed by reuse and rendering. Integration should retain immutable evidence
   and content-based reuse while resolving a valid current locator for rendering.

## Inspection evidence and limits

- Reviewed producer commit `8ab7cc9df35b3ee60b7da8a2256d0dfdcc87f5e7`
  (`chapter-extraction-k5`) against current parent `da663343`. The intervening
  extraction changes concern latest-manifest resolution, stage-specific code
  versioning and store reuse; the extraction/layout algorithm and the cited
  failure paths remain. Inspected `urg/extraction.py`, `urg/chapter_layout.py`,
  the relevant CLI, `tests/test_chapter_extraction.py`, dependency/store behavior,
  stage notes, source selection and the brief's source/evidence ADRs.
- No tests, builds, lints, formats or extraction runs were performed. Existing
  test source was inspected, not treated as a fresh passing test result. Region
  renders of recorded artifacts were used for visual inspection only. No
  production or test code changed.
- Graph indexing failed before discovery with
  `codebase-memory-mcp: CBM CLI could not start because a pre-coordination or unverified CBM generation is active; close all CBM sessions and commands, then retry.`
  Used direct source reads; no graph coverage/completeness claim is made.
- Recorded run `8bcaa2c8ad07ad19a25184ae9a0f2a56ebd6b3dcd5b2488117ceb16a7a3861d2`
  names the extraction artifacts below. Its recorded boundary, anchor and
  representative checks pass for all books. Their method digest is
  `urg 0.1.0 source-sha256:1faafeb1d560a200917e6f345926157ab5ed13c81b454435a76b890903be7f9a`;
  current extraction code reports
  `urg 0.1.0 source-sha256:342127b0ddb24b92e293e969a3660bde24c446b7cce276cd35a3fffe3fc778c6`.
  These are existing visual evidence, not a fresh current-version stage run.
  Anchor rendering verifies each source PDF's stored SHA-256 before opening it.

| Book item key | Recorded extraction artifact | Lines / resolved anchors |
|---|---|---|
| `6IQTDYAW` | `de97bef9e0d0fb20ba517253d73d367a2b7f9d37696990681cd1ece4f501b420` | 711 / 711 |
| `H3MVK7J5` | `02329a5192facd7de6ac8790cc18ecd82300a91ab7802ee7e0e2fad29ce67374` | 406 / 406 |
| `PZZBPXX9` | `6f8622c946b75df86e95756a581d20755a20b60903614eb3fa3d50bf52ca8f8e` | 1245 / 1245 |

Ten evenly distributed evidence items per book were rendered with `render_anchor`
and compared with the recorded text, page index and printed label. The following
suffixes take their book item key and a colon as prefix:

| Book | Ten sampled evidence suffixes |
|---|---|
| `6IQTDYAW` | `p0109-b000-l00`, `p0111-b004-l01`, `p0112-b026-l02`, `p0113-b033-l00`, `p0115-b000-l01`, `p0116-b001-l01`, `p0117-b023-l00`, `p0118-b035-l00`, `p0120-b005-l00`, `p0122-b011-l03` |
| `H3MVK7J5` | `p0055-b000-l00`, `p0056-b005-l01`, `p0057-b004-l02`, `p0057-b022-l07`, `p0058-b012-l02`, `p0059-b015-l01`, `p0060-b009-l00`, `p0061-b007-l01`, `p0061-b026-l01`, `p0063-b001-l04` |
| `PZZBPXX9` | `p0390-b000-l00`, `p0393-b008-l01`, `p0397-b018-l00`, `p0401-b010-l00`, `p0405-b003-l01`, `p0408-b026-l00`, `p0412-b016-l00`, `p0416-b011-l00`, `p0420-b003-l01`, `p0423-b005-l00` |

The regions match the intended passages. PFPL's flattened mathematical text and
control-character/ligature encodings agree with the documented limitations;
region correspondence does not establish faithful mathematical transcription.

Additional element samples were `6IQTDYAW:e0070` (heading),
`6IQTDYAW:e0159` (code), `6IQTDYAW:e0135` (figure),
`H3MVK7J5:e0062` (heading), `H3MVK7J5:e0045` (code),
`H3MVK7J5:e0010` (inference rule), `PZZBPXX9:e0296` (heading)
and `PZZBPXX9:e0278` (code). Their regions contain the expected elements.
No selected artifact classifies a caption; PFPL and Regex have no classified
figure, and CI and Regex have no inference rule. No nonexistent type was counted
as a sampled element.

Full-page inspection confirms the opening and final pages at CI 109/122,
PFPL 55/63 and Regex 390/423; the following pages 123/64/424 visibly begin the
next chapters. The printed ranges 97–110, 36–44 and 375–408 agree with the
records; PFPL's opener has an explicitly inferred label. CI page 110 retains
both margin-note paragraphs as `e0024`/`e0025` after the body, consistent with its
reading-order defect `d003` and the documented limitation. PFPL rule `e0010`
near the bottom of page 55 is retained rather than discarded as furniture.
Regex evidence `p0423-b005-l00` retains the running foot and label 408 as
furniture without making it a body paragraph.

Defect samples correspond to visible/source-layer problems: CI `d003` names
margin-note block ordering on page 110; PFPL `d002`/`d003` name control-code
transition arrows and unexpanded ligatures on page 55, and its page-label
fallback is explicit; Regex `d001` identifies the out-of-order block on page 419
(the short bold subheading before the regex examples). No additional finding is
raised for these disclosed limitations.

The remaining contracts are supported by inspected code/test cases: per-book
settings enter each dependency, batch exceptions are caught per book and stored
in the run report, page indexes and labels have separate fields/methods, IDs are
deterministic for unchanged inputs, and coverage explicitly says one chapter.
This inspection does not certify runtime behavior beyond the recorded evidence.

## Handoff

The two findings concern agreed extraction acceptance and need triage before
later stage reviews. Keep integration as a flat sibling under the existing
brief; it needs no new shared context. Insert it before `episode-analysis-k15`,
the first later sibling with live work, so its source coordinates do not drift.
Its body names this review; the findings remain in this review's commit.
Other reviews remain live, so retiring this leaf closes no parent.
