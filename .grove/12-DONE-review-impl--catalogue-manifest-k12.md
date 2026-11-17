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

## Decisions (running log)

- Review remains inspection-only under the kind procedure; no test, build, lint, format or importer runs. Graph CLI cannot start because a pre-coordination or unverified CBM generation is active; evidence will use direct source reads, not graph completeness claims.
- Storage identity is a material reuse risk: `urg/manifest.py:136` records key, absolute path, size and mtime_ns but no content digest. Equal-length replacement with restored mtime retains the dependency key and reuses stale document SHA-256/readability facts. This is acknowledged in `urg/store.py:61` but does not meet the evidence-preserving input identity requirement.
- Field matching is not one-to-one: `urg/manifest.py:302` constructs candidates once, and `urg/manifest.py:318-322` does not remove a selected candidate. Two unmatched RDF records with the same type/title can receive the same item key. Lines 329-339 flag the collision afterward but keep both identities and alias mappings. Record as a finding; integration owns repair.
- PDF count: pass. Zotero item `2W4XDZNQ` has PDF `JSCQ8KUZ` (`storage:start.pdf`) and ZIP `9ZKKS9VV`; counting PDFs rather than all attachments explains 1,248/1/31. `JC7TJ6VW` has only HTML `ECCJKPYR`, correctly counted as no PDF.
- Container ISBN: conditional defect at `urg/zotero_rdf.py:155`. Every record type merges direct and container ISBNs, so a book whose series/container has an `ISBN ...` identifier gains that ISBN. The current export's book-container identifiers are series/volume numbers, so this snapshot shows no affected book. Papers/chapters need container ISBNs; books must preserve the distinction. Record as a finding rather than claim existing sampled data is corrupted.
- The four remaining ISBN disagreements are missing parsed RDF ISBNs, not conflicting ISBN values: `J2QHAFUT` has database ISBN 9780769528229, `HZNDK5CI` 9781424425280, `UQW738J2` 9783540705932 and 9783540705949, and `5TQ3NASS` 9780984527434. All have empty parsed RDF ISBN lists. Their RDF export IDs contain those ISBNs (UQW738J2 URL-encodes the separating space); their direct identifier is a URI and their isPartOf is an ISSN resource reference. The reader extracts neither ISBNs from the export ID nor from resource references. The raw export and identifiers remain available; no finding for this visible missing-field disagreement.
- Linking: field-match fails one-to-one acceptance as recorded above. Item-number mismatch detection passes: `urg/manifest.py:343-367` checks library, deletion, type and normalized title; lines 683-690 add disagreement evidence and lines 777-782 require review. A wrong same-type/title-changed numeric link stays visible rather than being called reconciled; the inspected test covers that case.
- Database safety: pass for the import path. `run_import` passes a temporary hashed copy to `read_snapshot`; `_connect` opens only that path with immutable=1 and `_read` executes SELECTs. No production write connection found in the inspected stage. Nonempty WAL is refused before copy. The review itself copied the live file and queried the copy; source/copy/source hashes agreed, and the final live digest remained `ac346672363884a754aa8b64be3bc1890faf937237588db1c5882fc686ab7206`, matching the manifest database identity. WAL size was zero.
- No primary PDF: pass. Attachment lists, several-PDF evidence, availability counts and the human summary enumerate candidates; no selected/primary PDF is assigned by the inspected stage. The SwiftUI book retains both PDFs without selection.
- Reuse: configuration/code changes pass by source inspection, subject to the storage identity finding. `dependency_records` includes configuration and code version; the canonical dependency record determines its key. Manifest changes propagate to aliases through the manifest key. Current `code_version(__name__)` hashes the stage and transitive URG imports, including shared store code; the producer used a whole-package digest. In a fresh CLI process both invalidate on relevant source changes. No runtime checks were run.
- Ten-entry sample against a hashed, immutable temporary Zotero copy: `J2QHAFUT` (item 14, one PDF, needs-review), `R9QVA56N` (201, two PDFs, needs-review), `HZNDK5CI` (291, one PDF, needs-review), `UQW738J2` (367, one PDF, needs-review), `8XA4QK9K` (862, two PDFs, needs-review), `HTNL84KG` (894, SwiftUI book, two PDFs, needs-review), `LRBPIDAG` (1025, two PDFs, needs-review), `5TQ3NASS` (3860, one PDF, needs-review), `JC7TJ6VW` (4656, no PDF/one HTML, needs-review), `2W4XDZNQ` (7465, one PDF/one ZIP, reconciled). Each agrees on database ID, library item key, title, item type and complete database child-attachment key set. All 15 existing attachment-file SHA-256 values agree with the files on disk. This checks file identity, not edition correctness or passage fidelity. Stored manifest key: `8d58abdc32b1e85b1bfa8d8a0268932b6e5617fabbb07d8c539c49975f982c3d`; RDF snapshot SHA-256: `a37c41cea354d06ed375fdd2d7ff4fab7e66d9ae5c7d60e3e9121fcf73f22be7`.
- Source and recorded tests were inspected, including producer commit `559f75a4a630ff4bea61c5b21f0715b79020641a` and subsequent manifest/store/version differences. Existing tests cover normal field matching, wrong numeric title, container paper ISBN, unchanged reuse, mtime change, database unchanged and WAL refusal; they do not establish the three adverse conditions above. Findings go in this review's commit for integration. No production or test changes made.
- The identity and evidence-validity findings need triage against agreed acceptance. Cut a flat `integrate-review-impl` sibling immediately before `extraction-probe-k13`, the first later sibling with live work, so no intervening session can move the cited source. Its body names this review; findings and limitations live in this review's commit. Other reviews remain live, so retirement closes no parent.
