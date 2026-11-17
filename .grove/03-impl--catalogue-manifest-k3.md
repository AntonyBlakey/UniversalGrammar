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
