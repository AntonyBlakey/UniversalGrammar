# resumability-k27

**Integrates:** resumability-k19


## Goal

Triage the findings from the committed resumability-k19 review, apply the
repairs that meet the acceptance and material-risk threshold, and verify the
result against the resumability contract.



## Context

Read the findings and evidence from the resumability-k19 commit. The reviewed
producer is resumability-k10. Its contract and the root acceptance conditions
remain the basis for judgment.

## Done when

- Each finding has a source-supported disposition.
- Accepted repairs and remaining acceptance checks have appropriate recorded
  verification.
- The durable documentation and evidence agree with the resulting behavior,
  including any accepted trade-offs.

## Notes

This is a flat sibling sharing the root context. It precedes the completion
report review because it consumes findings anchored to the current source.
Read the review itself rather than treating this leaf as a predetermined repair
list. Keep any unfulfilled acceptance work live.

## Decisions (running log)

- R1 is a real issue. The source supports it. Section S7 of the old transcript
  refuses `c001`, applies a correction to another book and exits 1. Its one counted
  model call is a refused `claude --version` probe (`urg/model.py`
  `_harness_version`), not an inference call. Disposition: repair. The repair has
  three parts: give `c001` a valid reviewed target, record a complete real run, then
  record a correction run through the reports.
- `c001` moves to `6IQTDYAW:2d5a0f4cd696:i023`. That episode is the same unary-operator
  episode in the current analysis. Its evidence ends at e0066, so it has the fault that
  `c001` names. Elements e0067 ("The other unary operator is logical not.") and e0068
  (`case BANG`) sit outside it. The revised evidence keeps every element of i023
  (with captions e0058 and e0059) and adds e0067 and e0068. I checked the element texts
  in the stored extraction. This is a manual move of one reviewed correction, not
  automatic retargeting. The reviewer excluded automatic retargeting.
- The transcript now runs `task pipeline` for each section and stops when a section
  fails. A new Taskfile variable `CORRECTIONS_DIR` lets S1 to S6 run with no
  corrections. S7 then adds the first correction to `data/` with the real model, and
  S8 restarts with every model call refused. The shim logs version probes only when it
  refuses them, so each "called" line is one inference call.
- The old transcript is adverse evidence. The k19 review quotes it, and it stays in
  the history at commit 38f81e0. The new transcript replaces the file, and
  `docs/resumability.md` names the old commit.
- R2 is a real issue. Disposition: repair. `scripts/resumability-mutations.py` applies
  nine mutations, runs `tests/test_resumability.py`, restores each file and records the
  failing tests in `docs/resumability-mutations.txt`. In the first pass two mutations
  survived. M3c dropped the instructions from the analysis run report, and the test did
  not check run reports. M4 dropped the source hash from the code version, and the
  test checked only the prefix `urg `. The dependency test now checks the roles of the
  three run reports and the full code-version form. Both mutations now fail that test.
- The extraction key in the response dependency stays as the review accepted it.
- The final mutation record shows nine of nine mutations caught. The restored
  source passes 20 of 20 resumability tests, and `urg/` matches the commit.
- The first transcript attempt in this session stopped in S7, and that failure is
  real evidence. The commits after resumability-k10 (90e978b to 7ea5937) changed `urg/`.
  S1 therefore wrote a new source manifest and new extractions. It analysed every book
  again with four real model calls: three analyses and one discovery. The new analysis
  gave new interpretation ids, so `c001` named a missing interpretation again and the
  pipeline stopped. This repeats the known limit: a new analysis breaks old corrections.
- `c001` moves again, to `6IQTDYAW:4c555fc18422:i023`. I checked that episode in the new
  analysis. Its evidence is e0051 to e0059 and e0064 to e0066, so it ends at e0066 and
  has the same fault. Episode i028 and move i029 hold e0067 and e0068. The revised
  evidence list is unchanged. The record of the failed attempt stays in the scratchpad
  only. The committed transcript records the second attempt.
