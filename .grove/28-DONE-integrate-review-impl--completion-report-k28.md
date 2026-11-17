# completion-report-k28

**Integrates:** completion-report-k20

## Goal

Triage the findings from completion-report-k20 against the agreed vertical-slice
acceptance, apply the necessary repairs, and record their verification.

## Context

Read the findings from the review's committed artifact. The parent brief and
the human milestone request remain the acceptance authority.

## Done when

Each finding has an evidence-based disposition. Accepted repairs and required
acceptance checks have appropriate recorded verification, and any remaining
work is explicit under Grove's scope and handoff rules.

## Notes

This task's charter is the review handle, rather than a copied findings list.

## Decisions (running log)

Triage reads `docs/milestones/vertical-slice-completion-review.md` from commit `bc13f2a`. Each finding was checked against the source and the stored evidence.

- **R1, report claims: a real issue. Repair the report.** Lines 7, 30 and 100 claim a complete pipeline run, but R1 and R2 stop at corrections with status 1. Lines 154, 168, 205, 208 and 264 describe the transcript that resumability-k27 replaced. The current correction targets `6IQTDYAW:4c555fc18422:i023`. Current S7 runs the full pipeline on `data/` with one model call and goes from 99 to 106 artifacts. Current S8 stays at 106 with no model call. Current S2 records 99 artifacts. Current S5 damages `8343a0ea…`, the analysis of `H3MVK7J5`. The review named `c3de0bff…` for S5, which is the unchanged analysis of `PZZBPXX9`. That detail of the review is wrong, and the finding stands. The report index holds 378 anchors with 344 distinct targets, not 354 links. The next step no longer follows from "every recovery section failed", so the report states the successful manual retargeting and keeps automatic targeting as one option.
- **R2, script exit status: a real issue. Repair the script.** `scripts/reproduction-transcript.sh` ends with `model_calls`, which returns success after any failure. The repaired script checks each outcome and exits non-zero when one fails. It accepts only the corrections refusal of a stale target as expected. It also records the changed paths and a SHA-256 inventory of its repository and input subjects before and after the run.
- **R3, library identity: a real issue with a small repair.** `resolve_document` compares only the item key. The repair compares the complete source identity, so a record of another library cannot serve the selection.
- **R4, two-manifest verification: a real gap in verification.** The repair adds a test with two manifests in the store, in which the pin names the older one. A temporary mutation that prefers the pin must fail that test.
- **No rerun of the real-model reproduction.** A rerun makes four model calls, needs Zotero closed and gives a new discovery. Every figure of sections 3 to 6 would then change. The report keeps the recorded run as its evidence and states which script version recorded it.

## Verification

- **R3 and R4.** `resolve_document` now requires equal source identities. Two tests are new. The first stores two manifests and pins the older one, which stays present. The second stores a manifest whose record has the same item key in library 2. The suite of `tests/test_chapter_extraction.py` passes: 18 tests. A temporary mutation that prefers the pinned manifest fails three tests, the two new tests among them. A temporary mutation that compares only the item key fails the library test. The source was restored after each mutation, and `cmp` confirmed it.
- **R2.** Stub programs named `task` and `claude` on `PATH` ran the script in seven scenarios. The expected stale-target refusal and a clean pipeline exit 0. Another refusal, an earlier stage failure, a discovery failure, a model call in the restart and a changed subject each exit 1, and the final section names the failed check.
- **R1.** The report now states the two-part run, the checks of the present script, the history of the correction target, the current S2, S5 and S7 figures, the link count and the changed next step. The prose checker reports no new rule violation on the changed lines. One advisory flag remains on a table row that this leaf did not change.
- **Checks.** `task check` passes: lint, types and 158 tests.
- **Remaining work.** None for this leaf. A new real-model reproduction run with the present script stays optional. The report states that the recorded run predates the checks.
