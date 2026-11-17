# episode-analysis-k24

**Integrates:** episode-analysis-k15

## Goal

Triage the findings from the review's committed artifact and integrate the
actionable ones against the agreed episode-analysis contract.

## Context

Read the commit for `episode-analysis-k15` and its durable review report at
`docs/stages/episode-analysis-review.md`. The reviewed producer is
`episode-analysis-k6`.

## Done when

Every review finding has an evidence-based disposition. Any accepted repair is
implemented and verified through the repository's existing task workflow, and
the durable record explains the resulting behavior and remaining limitations.

## Notes

Read the findings from the review commit; this task does not preselect their
dispositions or make the review's recommendations its charter.

<!-- tc: depart spelling long-sentence semicolon because Grove wrote the Done when and Notes text as the task contract -->

## Decisions (running log)

- R1 is a real issue. The stage document promised that the raw response stays in the store. `parse_claude_result` and `ClaudeCliModel.call` raised before `obtain_response` wrote anything. A failed call therefore lost its output.
- The repair keeps the output, because the gap broke the agreed artifact contract. `ModelError` now carries an optional `FailedOutput` with stdout, stderr and a reason. The timeout path keeps the partial output from `TimeoutExpired`. The provider path keeps the parsed metadata.
- A failed call gets its own artifact name, `episode-analysis-failed-response`. The review required that a failure never becomes a reusable answer. A separate name makes that true by construction, because `store.find` for a response cannot match it. Each failure gets an ordinal, so a rerun keeps every failed attempt and calls the model again.
- The chapter status stays `failed`. The run report gains `failed_response_key`. A call that never ran, such as a missing executable, keeps nothing.
- The same gap exists in `urg/discovery.py` `obtain_response`. That stage is outside this leaf. The live review `pattern-report-k16` covers it, so this leaf records the gap in the stage document and does not repair it.
- Verification: eight new tests use recorded envelopes and a replaced subprocess, with no model call. `task check` passed, with 133 tests.
- No new review leaf. The repair is local to the boundary and the response step, and the tests pin its behaviour.
