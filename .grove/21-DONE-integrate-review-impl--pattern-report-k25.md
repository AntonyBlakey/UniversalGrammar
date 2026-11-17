# pattern-report-k25

**Integrates:** pattern-report-k16

## Goal

Triage the committed review and integrate actionable findings against the agreed
pattern-discovery and pattern-report contract.

## Context

Read the commit for `pattern-report-k16` and its durable review artifact at
`docs/stages/pattern-discovery-review.md`. The reviewed producer is
`pattern-report-k7`.

## Done when

Every finding has an evidence-based disposition. Accepted repairs are implemented
and verified through the repository's existing task workflow. The durable record
explains the resulting behavior and any remaining limitations against the agreed
acceptance conditions.

## Notes

Read the findings from the review commit. This task does not preselect their
dispositions or turn the review's recommendations into its charter.

<!-- tc: depart spelling because Grove wrote the Done when and Notes text as the task contract -->

## Decisions (running log)

- R1 is a real issue. `RULE.match` checked only the head, the arrow and one character. A rule such as `Recipe -> Part -> Other` passed the check.
- The repair checks the whole rule with `RULE.fullmatch`. A rule is a name, an arrow and one or more parts. A part is a name with an optional `?`, `*` or `+`. A rule that fails the check rejects its pattern with a reason.
- The first run uses `+` in four rules, such as `Solution -> Intro Variant+`. Instructions version 1 explains only `?` and `*`. The checker accepts `+` as one or more parts, and the method text and the stage document name it. A test holds all 14 rules of the first run, so the repair keeps each existing fragment.
- The instructions stay unchanged, because a change of the instructions changes the request and calls the model again. The stage document records that a later instructions version can name `+`.
- R2 is a real issue. `supporting` required at least one citation, so one empty list made the whole answer malformed. The field now accepts an empty list. The per-pattern check rejects the pattern with the minimum-support reason, and the valid patterns stay accepted. A missing `supporting` field is still a malformed answer.
- R3 is a real issue in the definition, not in the checker. The code counted only supporting citations as fits. The stage document said that an exception also fits. The resolution keeps the code rule: an observation fits only when an accepted pattern cites it, or an ancestor section, as supporting. An exception or an unresolved citation does not fit, and the unfitted entry names that pattern and role.
- The unfitted list is the coverage of the proposal, not an independent judgement. The two observations that the review named, `6IQTDYAW:0fbbac3a863e:i003` and `H3MVK7J5:da01f8e04a43:i001`, fit pattern p008, but the model did not cite them. They stay in the list. The stage does not add a child move to the pattern of its parent, because the review warned against that classification.
- The report heading and the summary line now say "Observations that no pattern supports". The record field keeps the name `unfitted`, because the weighting, change and report stages read it. The stage document names the two omissions in its results and lists the omissions as a known limitation.
- R4 is a real issue, the same gap that `episode-analysis-k24` repaired for analysis. `obtain_response` now catches `ModelError`. When the boundary attached output, the stage keeps the request, stdout, stderr and the failure metadata as `pattern-discovery-failed-response`, and the run fails with that key.
- The separate artifact name means that `store.find` for a response never matches a failure. Each failure has an ordinal, so a rerun calls the model again and keeps every failed attempt. A call that never ran keeps nothing.
- The failed-output code repeats about 40 lines of `urg/analysis.py`. A shared helper would change the code version of `urg/analysis.py` and would rekey every stored analysis. This leaf accepts the trade-off. A later change to the analysis stage can move both copies into one helper.
- Verification: new tests cover the 14 first-run rules and nine malformed rules. Other new tests cover an empty support list, a missing support field and the fit rule for exceptions. Three tests cover a failed call, a timed-out call with partial output and a call that never ran. The tests use recorded answers and envelopes, with no model call. `task check` passed, with 149 tests.
- This leaf made no real discovery run. The code change rekeys the discovery and report artifacts, but not the response artifact. A rerun therefore reuses the stored response and makes no model call.
- No new review leaf. Each repair is local to the checker, the response step or the labels, and the tests pin its behaviour.
