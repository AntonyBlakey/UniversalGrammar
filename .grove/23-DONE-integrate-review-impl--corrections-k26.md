# corrections-k26

**Integrates:** corrections-k17


## Goal

Triage the findings from the committed corrections-k17 review, apply the repairs
that meet the acceptance and material-risk threshold, and verify the resulting
correction stage.



## Context

Read the findings and evidence from the corrections-k17 commit. The reviewed
producer is corrections-k8; its contract remains the basis for acceptance.

## Done when

- Each finding has a source-supported disposition.
- Accepted repairs satisfy the correction-stage contract and have appropriate
  recorded verification.
- The durable stage documentation and review evidence agree with the resulting
  behavior, including any accepted trade-offs.

## Notes

This sibling precedes the remaining review work because it consumes the review's
source-anchored findings. Read the review itself rather than treating this task
as a predetermined repair list.

## Decisions (running log)

- R1 accepted and repaired. `urg/changes.py` compares each corrected interpretation with its version in the base analysis. It lists every correction in that interval. An alternative reading has no base version, so its fields count as added. The record schema is version 2.
- R2 accepted and repaired. One check governs the automatic search and an explicit `--before`. It adds the instructions hash and the model to the method comparison. The attempt and the file paths stay outside it, because they do not change the model input.
- R3 accepted and repaired. `urg/corrections.py` refuses an `episode` reference to an interpretation that is not an episode. The analysis code stays unchanged, so the analysis keys stay the same.
- R4 accepted and repaired. The comparison covers basis, books and representation, and the notes of observations that both runs cite in one role.
- The missing render for `e0067` and `e0068` is accepted as a trade-off of the report stage. The stage document records it as a known limitation.
- Verification: `task check` passed with 156 tests. The repaired summary `c75a09b7` gives 3 correction, 250 rerun and 20 either differences.
- The working store has `latest` corrections run `24f6c9b1`, so the automatic search refuses the pinned pair. The summary ran on a store copy pinned to `43c0bff6`, and no `latest` pointer moved.
