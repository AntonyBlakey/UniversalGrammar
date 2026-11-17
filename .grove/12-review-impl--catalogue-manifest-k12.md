# catalogue-manifest-k12

**Reviews:** catalogue-manifest-k3

## Goal

Check the catalogue-import stage that `catalogue-manifest-k3` built. Compare sampled source-manifest entries with the Zotero library.

## Context

The stage lives in `urg/manifest.py`, `urg/zotero_rdf.py`, `urg/zotero_db.py`, `urg/store.py` and `urg/cli.py`. The tests are in `tests/`. Run `mise exec -- task check` for lint, type check and tests. Run `mise exec -- task catalogue-manifest` for the real import. The stage writes three artifacts under `data/artifacts/`: `export-snapshot`, `source-manifest` and `alias-table`.

The decisions in `.grove/03-DONE-impl--catalogue-manifest-k3.md` record the rules this review tests.

## Done when

- The review reads each concern below and records a verdict for each.
- The review samples at least ten source-manifest entries and compares each with the Zotero library.
- The sample includes a book with several PDFs, the book with no PDF (`JC7TJ6VW`) and two entries that need review.
- Each defect becomes a finding with a file, a line and a failure case.

## Notes

Concerns:

- **PDF count.** The real run counts 1,248 books with one PDF, 1 with none and 31 with several. The brief gives 1,247, 1 and 32. The leaf explains the difference by its PDF rule. Check the rule against books that hold a PDF and another attachment, such as `2W4XDZNQ`.
- **Container ISBN.** The RDF reader now takes ISBNs from `dcterms:isPartOf`. Check that a book record does not gain an ISBN from a series or another container. Explain the 4 ISBN disagreements that remain.
- **Linking.** The stage links a record by item number, attachment parent or field match, in that order. Check that a field match cannot link two records to one item. Check that the item-number check catches a wrong link.
- **Database safety.** The stage reads a hashed copy of `zotero.sqlite` and refuses a non-empty write-ahead log. Check that no code path opens the live database for writing.
- **Storage identity.** The dependency record identifies the storage files as a file set. Check which file properties enter that identity. Decide whether a changed file can keep its identity.
- **No primary PDF.** The manifest lists each PDF of a book and chooses none. Check that no field or summary line implies a choice.
- **Reuse.** Unchanged inputs reuse the stored artifacts. Check that a change to the configuration or the code version rebuilds them.
