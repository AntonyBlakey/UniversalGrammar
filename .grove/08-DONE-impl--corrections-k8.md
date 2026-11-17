# corrections-k8


## Goal

Record corrections to interpretations, and regenerate only the derived results that each correction affects.

## Context

A correction creates a new interpretation version. It never overwrites evidence or an earlier version (ADR `evidence-before-interpretation`).

- **Inputs.** The interpretation versions. Correction records written by the human or a reviewer. Each record names its target interpretation and version, the change, its rationale and its author.
- **Outputs.** New interpretation versions, the correction history, the regenerated patterns and report, and a change summary that lists changed and reused artifacts.
- **Test seam.** A fixture correction moves an episode boundary. The tests check that extraction does not run, that the original version stays readable and that only the dependent derived results regenerate.

## Done when

- A correction can change an episode boundary, a label or a relationship, and it can add an alternative reading.
- The stage refuses a correction whose target version is not the current version.
- One substantive correction on the real analysis is recorded with its rationale. The correction comes from a review finding or from close reading.
- The change summary for that correction shows what changed in the derived results and what was reused.
- The last act of the session cuts `review-corrections`. The review checks the software and judges whether the demonstrated correction is faithful to its passages.

## Notes

- If derivation calls a model, a regenerated pattern set can differ in parts that the correction did not touch. Record which differences the correction caused and which the rerun caused.

## Decisions (running log)

- 2026-11-17. Correction records are JSON files in `corrections/` at the repository root, one correction for each file. Version control keeps them, because a human writes them and `data/` stays outside version control. The stage applies them in file-name order.
- 2026-11-17. Each run of the stage applies every correction again, starting from the latest `episode-analysis-run`. The current version of an interpretation is its version after the earlier corrections in that order. The stage refuses a correction whose target version is different, records the refusal in the run report, applies the other corrections and exits with status 1.
- 2026-11-17. A corrected analysis is an `episode-analysis` artifact with a `corrections` dependency record and the same record schema. An interpretation keeps its ID across versions. A corrected version has version n+1, review status `corrected` and a `correction` block. A book without corrections keeps its original analysis key, so discovery sees the same source identity for it.
- 2026-11-17. Discovery reads the latest `analysis-corrections-run` when it exists. That run must be based on the latest `episode-analysis-run`, or discovery stops with an error. Without a corrections run, discovery reads `episode-analysis-run` as before.
- 2026-11-17. `urg/analysis.py`, `urg/store.py`, `urg/model.py` and `urg/extraction.py` stay unchanged. A change to them changes the code version of the analysis stage. A rerun would then write new analysis keys, and discovery would call the model again for an unchanged inventory.
- 2026-11-17. A separate `change-summary` command runs after discovery and the report. It compares the discovery run over the base analyses with the latest discovery run. It finds the base run by its sources, settings, weights, instructions and code version, and it accepts `--before` when the search is ambiguous.
- 2026-11-17. The change summary attributes a pattern difference to the correction when the difference involves a corrected interpretation, or a move or relationship that refers to one. It attributes every other difference to the rerun of the model. Patterns of the two runs match by normalised name, then by the overlap of their cited observations. The match is a heuristic, and the summary says so.
- 2026-11-17. The real correction comes from close reading. Episode `6IQTDYAW:0fbbac3a863e:i022` (unary expressions, Crafting Interpreters 7.2.3) ends at `e0066`. The author announces two unary operators in `e0056`, and `e0067` and `e0068` give the second one, logical not, in the same `visitUnaryExpr` switch. The correction moves the end of the episode to `e0068`. Episode `i027` keeps those two elements, because the logical-not code also starts the truthiness side trip, and episodes may overlap.
- 2026-11-17. The affected observations also include the evidence elements that a correction adds to or removes from an interpretation. A pattern that cites one of those elements directly changes because of the correction.
- 2026-11-17. The demonstration uses only correction `c001`. A draft second correction removed `e0067` and `e0068` from episode `i027`. That draft contradicted the decision above, and it left move `i028` citing `e0068` outside its episode. The session deleted the draft, and it stopped the discovery runs that had started with the draft. No discovery response from those runs is in the store.
- 2026-11-17. The run before the correction is discovery run `f1e40eb0`. It reused model response `3119a52f`. Its key differs from the earlier key `e470dcc1`, because the change to `urg/discovery.py` changed the code version of discovery. The change summary compares runs of the same code version, so the comparison isolates the effect of the correction and the new model call.
- 2026-11-17. The real change summary `4a3f921d` gives 3 differences to the correction, 155 to the rerun and 14 to either cause. All 18 matched patterns changed. The variation of one model call hides the effect of one boundary move. The stage notes record this result as a limitation. This session did not make a second call over unchanged inputs to measure the variation, because that call costs a full discovery run and the task asks only to record the causes.
- 2026-11-17. The real run showed that `_ref_id` received the `uncertainty` field of a change. The fixture correction now also changes the uncertainty. The test fails with `KeyError: 'id'` without the fix and passes with it.
