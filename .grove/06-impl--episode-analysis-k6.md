# episode-analysis-k6


## Goal

Analyse the three recovered chapters into candidate interpretations: explanatory episodes, moves, relationships and alternative readings. Each interpretation cites its evidence.

## Context

The analysis starts from descriptions grounded in the passages. Labels are provisional, and no predefined catalogue of moves constrains them (ADR `emergent-categories-and-representation`). Episodes can overlap and cross section boundaries. An observation that fits no label stays in the records.

- **Inputs.** The extraction artifacts, a versioned file of analysis instructions and the model configuration.
- **Outputs.** Interpretation records. Each record holds an ID, a version, its kind, its evidence citations, a description and a provisional label. It also holds its author, its review status and its interpretation uncertainty. The stage also keeps the raw model responses.
- **Test seam.** The model boundary receives recorded responses. The tests check that each citation resolves to evidence, and that the stage rejects a malformed response.

## Done when

- One replaceable boundary carries every model call.
- The dependency record names the analysis instructions and the model configuration. The documentation states that this record does not guarantee identical model output on a rerun.
- The real model has analysed all three chapters, and the raw responses are kept.
- Validation rejects an interpretation that cites missing evidence.
- Each interpretation has the review status "proposed" until a review or a correction changes it.
- A change to the instructions invalidates the analysis but not the extraction.
- The last act of the session cuts `review-episode-analysis`. The review checks the software and compares sampled episodes with their passages.

## Notes

- The sibling projects shell the `claude` and `codex` CLIs for model calls. Either can sit behind the boundary.
