# extraction-probe-k4


## Goal

Probe PDF extraction on candidate books, and select three books with contrasting explanatory approaches. Name one chapter from each book for recovery.

## Context

The extraction quality of most PDFs is unknown. This probe answers the questions that the extraction leaf needs before it commits to a method:

- Does the PDF carry printed page labels, and an outline that marks chapter boundaries?
- Does the PDF have a text layer, or is it a scan that needs OCR?
- Can extraction recognise code blocks, figures and captions?
- Does the reading order hold on the rendered pages?

- **Inputs.** The source manifest from `catalogue-manifest`, and the readable PDFs that it lists.
- **Outputs.** Probe notes for each candidate. A machine-readable selection record that cites source identities and file SHA-256 values. For each selected book, the chosen chapter, its page range and its boundary evidence.
- **Test seam.** The probe code may be throwaway. The selection record is the committed product.

## Done when

- The probe covers at least six readable Computing books. The candidates span apparently different approaches, such as a tutorial with code, a theory text with proofs and a reference or cookbook.
- The selection rests on the observed contents of each book, not on its title alone.
- For each candidate, the notes record page labels, outline, text layer, code and figure recognition, and reading-order problems on rendered pages.
- The selection record names three books and one chapter in each, with a short rationale that cites the observed contents.
- The boundary evidence for each chapter names its outline entry, its headings and its page labels.
- The notes recommend an extraction method for `chapter-extraction` and state its known limitations.
- The last act of the session cuts `review-extraction-probe`, because every later stage depends on the selection. The review checks the rationale and the boundaries against the rendered books.

## Notes

- The book selection is a routine, reversible decision. Make it without asking the human, and record the rationale.
- A book that fails the probe stays in the notes with its defect. That record supports later batch work.

## Decisions (running log)

- The candidate pool is reconciled Computing books with exactly one readable PDF (834 books). Ten were probed.
- Crafting Interpreters chapter 7 is the tutorial pick. It was chosen over Grokking Deep Learning, which carries a personal licence watermark on every page.
- Practical Foundations for Programming Languages chapter 5 is the theory pick. Its page labels are malformed, so printed folios come from page text.
- Regular Expressions Cookbook chapter 6 is the recipe pick. Its Problem, Solution, Discussion frame contrasts with the other two.
- The committed products are in `docs/probes/`, because `/data/` is excluded from version control.
