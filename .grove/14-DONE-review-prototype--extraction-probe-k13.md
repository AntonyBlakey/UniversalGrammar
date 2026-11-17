# extraction-probe-k13

**Reviews:** extraction-probe-k4

## Goal

Review the extraction-probe prototype against the rendered books.

## Context

- `docs/probes/extraction-probe.md`: probe notes for ten candidate books, defects and the extraction recommendation.
- `docs/probes/chapter-selection.json`: three selected books with source identity, file SHA-256, chapter page range and boundary evidence.

## Contract

- At least six readable Computing books are probed, and they span tutorial, theory and reference or cookbook approaches.
- The selection rests on observed contents, not titles.
- The notes record page labels, outline, text layer, code and figure recognition, and reading-order problems.
- The record names three books with one chapter each, and gives a rationale that cites observed contents.
- The boundary evidence names the outline entry, the headings and the page labels.
- The notes recommend an extraction method for chapter-extraction, with its limitations.

## Done when

- Each chapter's first and last page indexes match the rendered book.
- Each rationale matches the rendered chapter contents.
- Each file SHA-256 matches the file in the source manifest.

## Notes

- Render the boundary pages at each first and last index to confirm them. Use page indexes from 0.

## Decisions (running log)

- This review is inspection-only. Read producer commit `7eae5453694e7c90a7b6b19fbe5f59fa2171bbbe`, the current probe artifacts and the source manifest; opened the three selected PDFs and rendered their first, last, following and representative interior pages. No test, build, lint, format or production pipeline commands ran. No production or test files changed.
- Boundary verdict: all three selected ranges match the rendered books. Crafting Interpreters chapter 7 occupies indexes 109–122, followed by chapter 8 at 123; the last page is the chapter's Design Note, with printed folio 110. Practical Foundations chapter 5 occupies 55–63, followed by chapter 6 at 64; the opener has no folio, so 36 is inferred, and the last folio is 44. Regular Expressions Cookbook chapter 6 occupies 390–423, followed by chapter 7 at 424; visible folios run 375–408. The last page contains the Perl listing and See Also section.
- Rationale verdict: the rendered contents support the three approaches. Crafting Interpreters combines narrated Java, margin asides and the closing Design Note. Practical Foundations uses numbered inference rules and rule-induction proofs; index 59 shows rules 5.6–5.8 and theorem 5.4. The cookbook repeats Problem, Solution, Discussion and See Also, with regex variants for different languages. The probe's stated rule-layout and figure-recognition limitations remain visible trade-offs, not new repair obligations.
- Identity verdict: each source identity and attachment resolves in manifest artifact `eccb9a1d42774e89b70a63300322d49a637607de174827155bdb7759c175d742`. Full-file SHA-256 matches both manifest and selection: `6IQTDYAW` / `YKKCVSYB` = `9f1126c8ba1b87a819b44d5447e7290e21efc2b175fd9c35c25907b6e25442f5`; `H3MVK7J5` / `ES9K77S4` = `366ba922fcde1b3e0c1000285fa5753c40d15c00fe622315b9e8af036c73fe89`; `PZZBPXX9` / `WP3VEURD` = `0036b6e37b1171a3de10e9249bab295e352c4f0082f40850c890664d988429ff`. Each PDF digest stayed unchanged across inspection.
- Probe coverage verdict: the committed notes enumerate ten readable Computing candidates spanning tutorial, theory and reference/cookbook approaches, with text-layer, label, outline, code and figure observations and a collective reading-order account. This review independently inspected the three selected PDFs; it did not repeat all ten candidate probes or certify the six-page sampling statistics. The throwaway producer script is not committed. These are evidence limits rather than claims of exhaustive verification.
- Finding F1 (material risk to the chapter-extraction handoff): `docs/probes/extraction-probe.md:44` says a chapter-boundary rule can sort by target page **or** skip Design Note entries; sorting alone does not fix this outline. The actual level-1 entries, sorted by 1-based target, are `Evaluating Expressions -> 110`, `Design Note: Static and Dynamic Typing -> 123`, `Statements and State -> 124`. The note also exists as a level-2 entry at 123. A next-level-1 boundary rule following the sort-only option would stop at zero-based index 121 and lose index 122, which the rendered running head identifies as part of chapter 7 and which the selection rationale explicitly includes. The heading confirmation in `docs/probes/extraction-probe.md:65` is a useful safeguard, but the recommendation needs to distinguish actual chapter entries from same-level supplemental entries, rather than teach that sorting repairs both defects. The JSON's boundary evidence also calls Statements and State the next level-1 entry without disclosing that it has filtered out the note. The explicit selected range is correct; this finding concerns the false extraction lesson and its material risk of truncating evidence. Integration should triage the finding against the existing contract and preserve the validated range.
- Verification provenance: the final read-only identity/outline inspection checked its inputs before and after. Selection SHA-256 was `7aeeaedf3e7055f267568218ced22a718e1c8963c1a8af02e01ca0b8035a6a85`; probe-notes SHA-256 was `c81e4481c9d3d0984ef56c420a3b55572f219eae2e2122a6fcefaaf83c09a29a`; manifest payload SHA-256 was `e5e2a86207413ecc3806c8338d62993bf594b127878a671f71dc2812c548bd44`. All stayed unchanged. The manifest directory key is the artifact identity, not this payload digest. Scratch PNGs under `/tmp/urg-review-k13/` are inspection aids, not committed evidence.
- Place the paired integration as a flat sibling before `chapter-extraction-k14`, the first later live sibling, so it can triage this review before intervening work moves its evidence. It serves the existing chapter-extraction acceptance by settling the extraction lesson; its body names this review, not a mandatory repair list. Other root work remains live, so retirement closes no parent.
