# resumability-k19

**Reviews:** resumability-k10

## Goal

Review the resumability work. Check each claim against its fixture test and its transcript section. Check that each test fails when the behaviour it guards is broken.

## Context

- `urg/store.py`: `ArtifactStore.find`, `reuse`, `write`, `load`, `replace_damaged` and the `latest` pointer. `reuse` is new in this leaf.
- `urg/analysis.py`, `urg/discovery.py`, `urg/extraction.py`, `urg/manifest.py`, `urg/corrections.py`, `urg/changes.py`, `urg/report.py` and `urg/weighted_report.py`: each stage now reuses through `store.reuse`. The attempt loops for model responses keep `find`.
- `tests/pipeline.py`: the fixture pipeline, the scripted model and `kill_at`, which kills a child process with SIGKILL at three points of a store write.
- `tests/test_resumability.py`: one test or one parametrised set for each claim.
- `docs/resumability.md`: the mechanism, the table from claim to test and transcript section, and the known limits.
- `docs/resumability-transcript.txt`: the real-data run. `scripts/resumability-transcript.sh` and `scripts/transcript_store.py` record it.
- `Taskfile.yml`: the `pipeline` task.
- The decision log in `.grove/10-DONE-impl--resumability-k10.md` records the gap, its remedy and the transcript findings.

## Done when

- The tests pass.
- For each of the six claims, the review reads the test and the transcript section, and it states whether they show the claim.
- The review breaks each guarded behaviour once and checks that a test fails. Include `reuse` replaced by `find`, a stage that skips the hash check in `load`, and a dependency record that leaves out one input.
- The review checks that each dependency record names each input in the claim 1 list, in `docs/resumability-transcript.txt` S3.
- The review judges whether the three kill points cover each window of a store write in which a kill leaves a different state.
- The review judges whether model responses should name their extraction by key. That rule made every model call repeat after the change to `urg/store.py`.
- The review checks that the S7 discovery call is the only model call that the correction needs.
- The review checks that the corrected analysis of `PZZBPXX9` is the only new analysis in S7.

## Notes

- Correction `c001` targets an interpretation of an earlier analysis. The current analysis does not hold it, so the corrections stage refuses it and exits 1. A human or a reviewer must give it a new target. This leaf did not, because the target needs a reading of the new analysis.
- Nothing deletes the directories that a kill leaves in `data/staging/`.

## Review outcome

The inspection is recorded in `docs/stages/resumability-review.md`. It maps
each claim to the fixture and transcript evidence, inventories dependencies,
and judges kill windows and model-response provenance. Two acceptance-evidence
findings require integration. The real-data run stops short of successful
correction regeneration; the requested mutation checks remain unperformed.
The review kind forbids test execution and production/test edits, so this
session inspected the recorded passing check rather than running tests or
mutations. Integration owns the remaining verification after triage.
