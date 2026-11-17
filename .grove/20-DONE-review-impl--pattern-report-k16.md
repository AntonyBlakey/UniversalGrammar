# pattern-report-k16

**Reviews:** pattern-report-k7

## Goal

Review the pattern-discovery and pattern-report stages, and compare sampled patterns with their supporting passages.

## Context

- `urg/discovery.py`: the observation inventory, the prompt, the answer schema, the pattern checks, the unfitted observations, reuse and the discovery record.
- `urg/report.py`: the static HTML report, the three layer pages, the renders and the report manifest.
- `urg/cli.py`: the `pattern-discovery` command and the `pattern-report` command.
- `docs/discovery/settings.json`, `docs/discovery/instructions.md` and `docs/discovery/model.json`: the discovery settings, the versioned instructions and the model configuration.
- `tests/test_pattern_discovery.py`: the tests over recorded model answers and real PDFs.
- `docs/stages/pattern-discovery.md`: the stage notes, the results of the first run and the known limitations.
- `docs/representation.md`: the representation note and its provisional decisions.
- Run `task pattern-discovery` to produce the artifacts in `data/artifacts/`. Version control excludes `data/`. A rerun with unchanged inputs makes no model call.

## Contract

- Each pattern names its supporting instances, its exceptions and its unresolved cases. Each citation resolves to an observation in the inventory.
- The stage rejects a pattern with a missing citation, a repeated citation, too few supporting instances or a malformed rule. The record keeps each rejected pattern with its reasons.
- The discovery record keeps the settings, the resolved weight of each book, the instructions version, the model and the response.
- A change of weight produces a new discovery run. It does not reweight an old run.
- The record lists each listed observation that fits no pattern.
- Each pattern has the review status `proposed`.
- The report keeps the three layers apart: observed structure, candidate interpretations and inferred patterns.
- Each link in the report resolves. Each cited element shows its page label, its page index and a render, or a note for a failed render.
- A rerun with unchanged inputs reuses the response, the discovery run and the report.

## Done when

- The tests pass, and each contract item has a test or a recorded check.
- For five sampled patterns, the supporting instances match the passages that they cite. Read the cited elements and the elements next to them.
- For each sampled pattern, the exceptions and the unresolved cases match their passages.
- The review records each pattern that its evidence does not support.
- The review checks whether each pattern of one book describes the style of that book.
- Each decision in `docs/representation.md` matches the patterns that it names.
- A sample of the unfitted observations contains no observation that a listed pattern plainly fits.

## Notes

The completed inspection is recorded in `docs/stages/pattern-discovery-review.md`.
It contains four material findings, the contract evidence, five passage
comparisons, the one-book and representation checks, and the unfitted sample.
No tests or pipeline commands were run; the report distinguishes recorded
verification from direct source and stored-artifact inspection.

An integration sibling is needed to triage the findings against the existing
acceptance conditions and verify accepted repairs. It shares the root scope and
is placed before the next live sibling so intervening changes do not move the
reviewed source before triage.
