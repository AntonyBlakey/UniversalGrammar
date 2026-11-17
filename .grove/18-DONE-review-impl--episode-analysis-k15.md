# episode-analysis-k15

**Reviews:** episode-analysis-k6

## Goal

Review the episode-analysis stage, and compare sampled interpretations with their passages.

## Context

- `urg/model.py`: the model boundary, the `claude -p` harness, the child environment and the recorded model for tests.
- `urg/analysis.py`: the prompt, the answer schema, citation checks, cascade rejection, reuse and the run report.
- `urg/version.py`: the per-stage code version. Each stage hashes its own module and the URG modules that it imports.
- `urg/cli.py`: the `episode-analysis` command.
- `docs/analysis/instructions.md` and `docs/analysis/model.json`: the versioned instructions and the model configuration.
- `tests/test_episode_analysis.py`: the tests over recorded model answers.
- `docs/stages/episode-analysis.md`: the stage notes, the results on the three chapters and the known limitations.
- Run `task episode-analysis` to produce the artifacts in `data/artifacts/`. Version control excludes `data/`. A rerun with unchanged inputs makes no model call.

## Contract

- One boundary carries every model call. The tests replace it with recorded answers.
- Each interpretation has an ID, a version, a kind, evidence citations, a description, a provisional label, an author, a review status and an interpretation uncertainty.
- Each interpretation has the review status `proposed`.
- Each citation resolves to an evidence line or a structure element of the extraction.
- The stage rejects an interpretation that cites missing evidence. It rejects a malformed answer, and it keeps the raw response.
- The dependency record names the instructions and the model configuration. The stage notes say that the record does not guarantee identical model output on a rerun.
- A change to the instructions invalidates the analysis but not the extraction.
- The instructions give no move catalogue. An observation that fits no label stays in the record.

## Done when

- The tests pass, and each contract item has a test or a recorded check.
- The real run covers all three chapters, and the store keeps each raw response.
- For each chapter, five sampled episodes match the passages that they cite. Read the cited elements and the elements next to them.
- For each chapter, sampled moves, relationships and alternative readings match their passages.
- The review records each interpretation that its evidence does not support.

## Notes

- Use `uv run urg render-anchor <item key> <evidence ID> --output <file>.png` to see a cited passage on its page.
- Look hard at three cases. Episodes that cross a section boundary need evidence on both sides. PFPL inference rules reach the model as text only. Long Regex Cookbook recipes can tempt the model into one episode per recipe.
- Check that the child environment removes the API key variables, so the run stays on subscription access.

## Decisions (running log)

The review found a material retention gap at the model adapter: malformed harness
output and partial output on timeout raise before the response artifact is
written. Record this as finding R1 in `docs/stages/episode-analysis-review.md`;
leave repair and its verification to integration.

The passage comparison uses the original three response/analysis generations,
including the original, uncorrected Crafting Interpreters analysis. All fifteen
sampled episodes and the sampled moves, relationships and alternative readings
are supported. Later corrections are not attributed to the producer.

Graph indexing failed because an incompatible active CBM generation prevented
startup. The review therefore uses direct source inspection, without claiming
graph coverage. It runs no tests, builds, lint, format commands or model calls.
The preceding chapter-extraction integration records 125 passing tests at the
current parent; this is recorded evidence, not a fresh review run.

The retention finding affects an explicit acceptance contract. Its integration
belongs as a flat sibling before the next live review, using this review's
handle as the handoff. It requires no new brief or review round.
