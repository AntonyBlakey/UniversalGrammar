# corrections-k17

**Reviews:** corrections-k8

## Goal

Review the corrections stage and the change summary, and judge whether the demonstrated correction is faithful to its passages.

## Context

- `urg/corrections.py`: the correction files, the checks, the new interpretation versions, the history and the `analysis-corrections-run` report.
- `urg/changes.py`: the search for the run before the corrections, the pattern match, the causes of the differences and the change summary.
- `urg/discovery.py` and `urg/report.py`: discovery reads the corrections run, and the report shows the versions and the corrections.
- `urg/cli.py`: the `corrections` command and the `change-summary` command.
- `corrections/c001-unary-not-ends-implementation.json`: the demonstrated correction.
- `tests/test_corrections.py`: the tests over a fixture correction that moves an episode boundary.
- `docs/stages/corrections.md`: the stage notes, the demonstration results and the known limitations.
- The decision log in `.grove/08-DONE-impl--corrections-k8.md` records the design choices.
- Run `task corrections`, `task pattern-discovery`, `task pattern-report` and `task change-summary` to see the artifacts in `data/artifacts/`. A rerun with unchanged inputs makes no model call.

## Contract

- A correction names one interpretation, its version, the change, the rationale and the author.
- A correction can change an episode boundary, a label or a relationship, and it can add an alternative reading.
- The stage refuses a correction whose target version is not the current version. It records each refusal with its reason.
- A correction creates a new interpretation version. The evidence and the earlier versions stay readable and unchanged.
- A correction runs no extraction and no episode analysis.
- Only the derived results that depend on a corrected analysis regenerate. The pipeline reuses the other artifacts.
- The change summary lists the changed and the reused artifacts.
- The change summary separates the pattern differences that the correction caused from those that the new model call caused.

## Done when

- The tests pass, and each contract item has a test or a recorded check.
- The review reads elements `e0050` to `e0072` of book `6IQTDYAW` and judges whether the new boundary of episode `i022` matches the text.
- The review judges whether the rationale, the new description and the uncertainty of the correction match the passages.
- The review checks the cause of each pattern difference in the real change summary against the rule in the stage notes.
- The review records each case where the cause rule gives a wrong or a doubtful cause.
- The review checks that the store holds no new extraction or analysis response from the correction.
- The review checks how the report shows the evidence of a corrected interpretation that has no render, such as `e0067` and `e0068`.

## Notes

- The cause of a difference is a heuristic. A single model call cannot show which differences a repeat call would also give.

## Decisions (running log)

- 2026-11-18. The close reading accepts the demonstrated boundary through e0068, the revised description and the medium uncertainty. All 172 recorded cause labels follow the documented rule; all three correction labels remain doubtful as causal claims. The durable evidence and case-by-case tally are in `docs/stages/corrections-review.md`.
- 2026-11-18. Four material findings require integration against the existing correction and summary contract. The review supplies source-derived cases and real omitted differences; it changes no production or test code and runs no tests, builds, lint, format commands or model calls. A fresh passing suite is not established by the inspected recorded evidence.
- 2026-11-18. The integration belongs as the next flat sibling because it consumes findings anchored to this source revision and completes correction-stage acceptance. It will triage the findings from this review's commit and own repairs and verification; later review work stays live.
