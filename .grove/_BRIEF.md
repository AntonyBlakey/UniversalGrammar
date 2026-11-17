# UniversalGrammar — brief

## Goal

Build the first URG vertical slice: an evidence-preserving research pipeline from the Zotero catalogue to weighted pattern reports. The pipeline must grow across the corpus while its categories and formal representation evolve.

## Done when

The six steps of the human's request work end to end, and the human has the completion report that the request specifies. In summary:

1. A catalogue import produces an inspectable source manifest that reconciles catalogue records with document files.
2. Extraction recovers one complete chapter from each of three contrasting books, with verified boundaries and source anchors.
3. Candidate explanatory structures cite their evidence. A generated report links each structure to its passages.
4. A recorded correction regenerates the affected derived results without new extraction.
5. A pattern report compares an equal-book baseline with a supplied weight configuration and documents its aggregation formula.
6. A restart reuses valid completed work. A correction invalidates only its dependants, and a weight change reuses extraction and analysis.

Each step that produces software has a completed review leaf. The review checks software behaviour and the faithfulness of the representation to the sampled passages.

## Decomposition

The milestone spans many sessions. The bootstrap leaf therefore records the settled requirements, and a planning leaf cuts the work.

- `vertical-slice` (planning): decompose the six steps into impl leaves and their review leaves. The first impl leaf builds the catalogue importer and its source manifest.

The planning leaf cut nine ordered siblings. Each leaf leaves the pipeline working and adds one stage or one demonstration:

1. `catalogue-manifest` (step 1): the importer, the source manifest and the research-artifact store with its dependency records.
2. `extraction-probe` (prototype): the probe of extraction quality and the selection of three books and chapters.
3. `chapter-extraction` (step 2): the evidence and the document structure of the three chapters.
4. `episode-analysis` (step 3): the interpretations behind the model boundary.
5. `pattern-report` (step 3): the discovery run, the patterns and the readable report.
6. `corrections` (step 4): versioned corrections and selective regeneration.
7. `weighted-reports` (step 5): the equal-book baseline and the weighted comparison.
8. `resumability` (step 6): the end-to-end demonstration of reuse and invalidation.
9. `completion-report`: the clean reproduction and the milestone report.

Every stage writes dependency records from the first leaf onwards. Step 6 therefore becomes a demonstration, not a retrofit.

No group of leaves earns a child node. No group has a separate subgoal that shares new context. Each producer cuts its own review leaf as its last act.

## Pointers

- The human's request, verbatim: `docs/milestones/vertical-slice.md`. It is the authority for the detail of each step and for the completion report.
- ADRs: `docs/adr/broad-corpus-selective-close-analysis.md`, `docs/adr/emergent-categories-and-representation.md`, `docs/adr/evidence-before-interpretation.md`, `docs/adr/weights-and-uncertainty.md` and `docs/adr/source-identity.md`.
- Catalogue terms in play (see `CONTEXT.md`): catalogue record, export snapshot, export-scoped ID, source identity, document file and source manifest.
- Analysis terms in play: evidence, interpretation, explanatory episode, correction, pattern, research artifact and dependency record.
- Test seams: see the next section.

## Test seams

The human agreed these two seams on 2026-11-17. Every leaf in this grove tests through them.

1. **Stage commands.** Each stage is a command over explicit inputs and a data directory. Tests run the commands on small fixtures and inspect the records that the commands write. The fixtures are a few RDF records, a Zotero database extract and two short PDFs.
2. **Model boundary.** One replaceable boundary carries every model call, and tests feed it recorded responses. The tests therefore check pipeline behaviour, not model quality. Review leaves judge faithfulness.

## On the horizon

- A discovery run under different weights. The milestone only reweights a fixed set of patterns, and it records discovery provenance for a later run.
- Batch processing across the 841 Computing books, after the slice works on three chapters.
- Import of the workbook R-IDs, after the human recovers the workbook. The mapping must name the export snapshot behind the workbook.

## Notes

- Inputs live in `inputs/`. Version control ignores that directory because it holds personal library data. The RDF snapshot there has SHA-256 `a37c41cea354d06ed375fdd2d7ff4fab7e66d9ae5c7d60e3e9121fcf73f22be7`.
- The host application cannot read `~/Downloads`, because a macOS privacy control blocks it. The human copies each input into `inputs/`.
- The RDF holds no attachment file paths. The Zotero database `~/Zotero/zotero.sqlite` supplies them, and the files live in `~/Zotero/storage/` (ADR `source-identity`).
- Zotero keeps its database in WAL mode. Read a copy, or open the live file read-only with the SQLite URI parameter `immutable=1`.
- The audit figures reproduce from the RDF alone: 2,723 catalogue records, 1,280 books and 841 Computing books. The earlier figure of 2,757 included 34 live items from a group library, and the export omits that library.
- The 841 Computing books are the books in the top-level Computing collection, including its subcollections. This session found no other rule for that figure.
- Of the 1,280 books, 1,247 have one PDF, 1 has none and 32 have several. The books with several PDFs are the first ambiguity cases for the manifest.
- The audit workbook is not on this machine, and the human is recovering it from a ChatGPT conversation. Until it returns, no R-ID mapping exists. An audit rebuilt from the RDF must not reuse R-IDs.
- Declare project tools in a repository-root `mise.toml`, and put recipes in a `Taskfile.yml` (the human's instruction).
- Sibling projects use Python with uv, hatchling, typer and pydantic, and Stylepack also uses PyMuPDF. Both Writegood and Stylepack shell the `claude` and `codex` CLIs for model calls. Both projects are in the parent directory.
- Run shell commands detached from the terminal. A command in the foreground makes the human's machine unusable (the human's instruction).
