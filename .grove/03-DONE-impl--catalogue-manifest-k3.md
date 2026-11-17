# catalogue-manifest-k3


## Goal

Import the Zotero catalogue and write an inspectable source manifest. The manifest reconciles each catalogue record with its document files.

## Context

This leaf writes the first code in the repository. It also builds the smallest research-artifact store, because every later stage writes through it. A later retrofit of dependency records would touch every stage.

- **Inputs.** The RDF export snapshot in `inputs/`, a read-only copy of the Zotero database, and the files in Zotero storage. The audit workbook is not available.
- **Outputs.** An export-snapshot record with its SHA-256. The source manifest, in a machine-readable form and in a readable summary. An alias table that maps each export-scoped ID to its source identity and names its snapshot.
- **Test seam.** The stage command runs over a fixture: a few RDF records, a database extract and two short PDFs. The fixture includes a book with several PDFs, a missing file and one file that backs two records. The tests inspect the records that the command writes.

## Done when

- A Taskfile recipe runs the import over the real inputs and writes the manifest.
- The manifest records, for each catalogue record:
  - the source identity, as the Zotero library and item key
  - the available author, edition and publication details, such as ISBN, edition statement, year and publisher
  - the original RDF identifiers, with the fingerprint of their export snapshot
  - the attachment records and their resolved file locations
  - the SHA-256 of each document file
  - availability, readability and reconciliation status
- Readability means that the PDF opens and reports a page count. The manifest does not claim that a file is the correct edition.
- The manifest lists each ambiguity with its evidence: several PDFs, no PDF, one file behind several records and disagreement between the RDF and the database. The importer never selects the first plausible PDF.
- Each import checks that each RDF `#item_N` agrees with the database item ID, and records the result.
- The import verifies the audit figures of 2,723 records, 1,280 books and 841 Computing books against the inputs. It records each discrepancy with its explanation.
- The workbook-mapping field exists and states that the workbook is unavailable. No R-ID is invented or reused.
- Each output carries a dependency record. The record names the input identities, the code version, the configuration and the schema version.
- A rerun with unchanged inputs reuses the manifest. The store does not accept an output with an incomplete dependency record or an interrupted write.
- Tests cover the identity mapping, the ambiguity cases and reuse.
- The last act of the session cuts `review-catalogue-manifest`. The review checks the software and compares sampled manifest entries with the Zotero library.

## Notes

- Use the conventions of the sibling projects: Python with uv, hatchling, typer and pydantic. Declare the tools in `mise.toml` and the recipes in `Taskfile.yml`.
- Decide where the data directory lives, and record the decision. Its contents come from the personal library, as `inputs/` does.

## Decisions (running log)

**Data directory.** The research-artifact store lives in `data/` at the repository root. `.gitignore` excludes it, as it excludes `inputs/`, because its contents come from the personal library. The command option `--data-dir` selects another location, such as a temporary directory in the tests.

**Tool pins.** `mise.toml` pins Python 3.14.10, uv 0.13.6, task 3.54.0, ruff 0.17.3 and pyright 1.1.414. Python is not the machine default 3.15.1, because PyMuPDF 2.1 depends on onnxruntime 1.32, which has no CPython 3.15 wheel. `uv.lock` pins the Python libraries.

**Database read.** The importer copies `zotero.sqlite` to a temporary file and hashes the copy. It hashes the source again and refuses the import when the two digests differ. It also refuses when `zotero.sqlite-wal` is not empty, because the `immutable=1` read ignores the write-ahead log. The SHA-256 of the copy is the database identity in the dependency record.

**Library identity.** A source identity names the local Zotero library ID, its type and the item key. The user library is library 1 of type `user`. The account name, the e-mail addresses and the sync user ID stay out of every output.

**PDF count.** A PDF is an attachment with the content type `application/pdf` or a `.pdf` path. An EPUB, a ZIP, an HTML snapshot or a linked URL is not a PDF. The real run counts 1,248 books with one PDF, 1 with none and 31 with several. The brief gives 1,247, 1 and 32. Those three figures are not audit figures, so the import reports its own counts and does not check them.

**Container ISBN.** Zotero exports the ISBN of a conference paper or a book chapter on its container, under `dcterms:isPartOf`, not on the record. The RDF reader takes the ISBNs from both places. Before this change, 366 records disagreed with the database on ISBN, and each had no ISBN on the RDF side. After it, 4 disagreements remain.

**Real run.** The import reads 2,723 records. It reconciles 2,656, marks 67 for review and leaves none unlinked. The audit figures of 2,723 records, 1,280 books and 841 Computing books agree with the inputs.
