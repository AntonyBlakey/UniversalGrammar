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
