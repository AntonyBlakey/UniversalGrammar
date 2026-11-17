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
