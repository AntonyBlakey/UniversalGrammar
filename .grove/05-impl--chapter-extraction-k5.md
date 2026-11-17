# chapter-extraction-k5


## Goal

Recover one complete chapter from each of the three selected books. Store each chapter as immutable evidence with source anchors.

## Context

- **Inputs.** The selection record from `extraction-probe`, and the PDFs that the source manifest resolves.
- **Outputs.** One extraction artifact for each book:
  - the book outline, which places the chapter inside its book
  - the document structure of the chapter: sections, headings, paragraphs in order, code blocks, figures and captions
  - the relationships among them, such as a caption to its figure and a paragraph to the listing that it cites
  - for each evidence item, a stable ID, the PDF page index, the printed page label, coordinates and the text span
  - the extraction method, its version, its configuration and its known limitations
  - a list of extraction defects, such as reading-order problems, OCR uncertainty and missing figures.
- **Test seam.** The stage command runs over a fixture PDF. The tests check that each anchor resolves to its text on its page, and that IDs stay stable across reruns.

## Done when

- The PDF page index and the printed page label are separate fields. Extraction never derives one from the other without recording how.
- A recorded check compares each chapter boundary with the rendered pages.
- A recorded check compares representative pages with their renders. For each chapter, the pages include the first page, the last page, a page with code and a page with a figure.
- Each defect that the checks find is in the defect list.
- An anchor can produce a render of its page region for inspection.
- A rerun with unchanged inputs reuses each extraction. A change to the extraction configuration invalidates only the affected books.
- A failure in one book does not stop the others. The stage records the failure for that book.
- The records state that they cover one chapter. They make no claim about the whole book.
- The last act of the session cuts `review-chapter-extraction`. The review checks the software and compares sampled evidence with the rendered pages.
