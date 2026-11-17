# pattern-report-k7


## Goal

Derive candidate patterns and grammar fragments from the observations in the three chapters. Generate a readable report that links each structure and pattern to its passages and source locations.

## Context

- **Inputs.** The observations: document structure from extraction and interpretations from analysis. The discovery settings.
- **Outputs.**
  - A discovery-run artifact that records its settings, its method and any model configuration.
  - Patterns. Each pattern names its supporting instances, its exceptions and its unresolved cases.
  - A generated report, in static HTML or Markdown. A reader moves from a pattern to its episodes, then to the evidence, its page label, its page index and a render.
  - A representation note in `docs/`. It names the observed cases that justify hierarchy, cross-references, attributes or refinement rules, and it lists the decisions that stay provisional.
- **Test seam.** The derivation runs over fixture interpretations. The tests check that each pattern instance resolves to an observation and that each report link resolves.

## Done when

- The report keeps three layers distinct: observed document structure, candidate episodes and relationships, and inferred patterns.
- The report lists the observations that fit no pattern.
- The discovery settings are complete enough to support a later discovery run under other weights.
- A rerun with unchanged observations and settings reuses the discovery run.
- The last act of the session cuts `review-pattern-report`. The review checks the software and compares sampled patterns with their supporting passages.

## Notes

- This report gives no weighted prevalence. `weighted-reports` adds the equal-book baseline and the weighted comparison.
