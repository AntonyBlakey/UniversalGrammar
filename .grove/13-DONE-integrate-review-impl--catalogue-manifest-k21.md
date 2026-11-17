# catalogue-manifest-k21

**Integrates:** catalogue-manifest-k12

## Goal

Triage the catalogue importer review against the agreed source-manifest and research-artifact contracts. Apply the findings that block acceptance or present a material risk, and record the reason for each disposition.

## Context

Read the findings from the commit for `catalogue-manifest-k12`. The reviewed producer is `catalogue-manifest-k3`. Reconcile the cited source with the current implementation and its recorded evidence before deciding what needs repair.

This is a flat sibling under the existing vertical-slice goal. It is placed immediately after the review so its source coordinates remain useful.

## Done when

- Each review finding has an evidence-based disposition: unclear contract, actionable defect, accepted trade-off or noise.
- Necessary repairs meet the agreed acceptance, with appropriate verification through the project's documented tasks and test seams.
- The disposition and verification evidence explain the resulting behavior and any remaining limitation.

## Notes

The findings belong to the review's commit, rather than this task's charter. A valid rejection or an accepted trade-off is an ordinary triage outcome; optional improvements do not widen the agreed milestone.

## Decisions (running log)

**F1, field match not one-to-one (`urg/manifest.py`): actionable defect, repaired.** The review is right. The field-match loop added a matched item to `claimed` but left it in `candidates`. Two unlinked RDF records with one type and title then both linked to one database item. The source-identity disagreement marked them for review. Both entries and both aliases still kept the duplicate identity.

That breaks the producer's identity mapping and the k12 check "a field match cannot link two records to one item". `link_records` now collects every field-match proposal first. It links a record only when no other record proposes the same item. Each rival record stays unlinked, with a `no-source-identity` ambiguity. Its evidence names the candidate item key and the rival records.

The test `test_a_field_match_links_one_record_to_one_item` adds a second "Field Match Book" record to the fixture. It checks that neither record links and that no two entries share an item key.

**F3, a book takes a container ISBN (`urg/zotero_rdf.py`): actionable defect, repaired.** The review is right. `_record` merged the container identifiers into the ISBNs of every item type. A book's container is its series, so a series ISBN would give the book a false ISBN. That ISBN then narrows field matches and feeds the RDF-versus-database ISBN comparison. The current export has no such book, so the defect is latent.

The merge now applies only to `CONTAINED_ITEM_TYPES`: bookSection, conferencePaper, encyclopediaArticle and dictionaryEntry. A count over `inputs/Zotero Library Export.rdf` gives the same container-only ISBN records before and after the change. These are 232 conferencePaper and 130 bookSection records. The existing paper test still passes. The new test `test_a_book_does_not_take_the_isbn_of_its_series` covers the book case.

The review also listed four remaining ISBN disagreements. The RDF holds these ISBNs only in `urn:isbn` `rdf:about` values, and they conflict with no value. They stay as review evidence and need no change.

**F2, storage fingerprint reads no content (`urg/manifest.py` `storage_fingerprint`): accepted trade-off.** The review is right. The fingerprint hashes the key, path, size and modification time of each attachment. A content replacement that keeps size and modification time reuses a manifest with a stale SHA-256 and stale readability. Reading every file on each run would close the gap. The local storage holds 22 GB, so every rerun would hash 22 GB to detect a rare edit.

The limit is already part of the agreed artifact contract. `InputIdentity` in `urg/store.py` documents that a `file-set` identity misses such a change. The stale hash cannot reach extraction silently. `_extract_book` in `urg/extraction.py` hashes the document again. It stops with an `ExtractionError` when that hash differs from the selection.

The remaining limit is narrow. A same-size, same-time replacement leaves the recorded SHA-256, page count and readability stale. They stay stale until the size or time of the file changes. Extraction then refuses that book and does not read the wrong text. To recover, change the modification time of the file, for example with `touch`, and run the import again.

**Verification.** `mise exec -- task check` passes: lint, pyright with 0 errors, and 122 tests.
