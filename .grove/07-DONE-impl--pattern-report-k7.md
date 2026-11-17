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

## Decisions (running log)

1. **Method.** Discovery makes one model call over the observation inventory of all analysed chapters. The stage checks the answer against the inventory. Reason: the analysis labels are free text, so label matching cannot group "poses guiding questions" with "states the problem". The stage mirrors `episode-analysis`: a `pattern-discovery-response` artifact keeps the raw answer, keyed by request digest and attempt, and a rerun reuses it.
2. **Settings.** `docs/discovery/settings.json` holds a version, the minimum number of supporting instances, the preference weights and the observation scope. The weights give a default and per-book overrides. The discovery record keeps the resolved weight of each book. The prompt states the weights. A weight change changes the request, so it produces a new discovery run and not a reweighting (ADR `weights-and-uncertainty`).
3. **Inventory.** The prompt lists every interpretation and every section of the three chapters. A pattern can also cite an element or an evidence line. The list of unfitted observations covers interpretations and sections, because the prompt lists them one by one. A section fits when the answer cites it or one of its ancestor sections.
4. **Basis.** The stage derives the layer basis of a pattern from the layers of its supporting observations. The model does not state it.
5. **Report.** The `pattern-report` artifact is static HTML with one page per layer: `structure.html` (observed document structure), `interpretations.html` (candidate episodes and relationships) and `index.html` (inferred patterns). Each element that an interpretation cites gets a PNG crop from `render_anchor`. The files sit flat in the artifact directory, because the store forbids "/" in payload names.
6. **No edit to `urg/analysis.py`.** `code_version` hashes the module, so an edit would give every stored analysis artifact a new key. Discovery imports from it instead.
7. **Representation.** `docs/representation.md` records four provisional forms, each justified by named patterns of the first run. The section tree stays a tree. Cross-references are typed edges, and a revision is a cross-reference of the type "revises". Attributes are open named properties. Grammar fragments stay text in the discovery record, and no parser reads them yet. Reason: the ADR `emergent-categories-and-representation` admits a form only when observed cases need it.
8. **First run.** The live run accepted 20 patterns, rejected none and left 226 listed observations unfitted. Seven patterns rest on one book. The minimum counts instances, not books, so the review leaf checks whether these patterns describe the style of one book.
