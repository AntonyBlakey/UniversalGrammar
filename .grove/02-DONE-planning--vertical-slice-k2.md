# vertical-slice-k2


## Goal

Decompose the URG vertical slice into session-sized impl leaves, in dependency order.



## Context

The root brief and `docs/milestones/vertical-slice.md` hold the requirements. The six steps form a chain. The source manifest feeds extraction, and extraction feeds analysis. Analysis feeds the correction, the reports and the resumability demonstration.

Step 6 asks every stage to record its dependencies. A later retrofit of dependency records would touch every stage, so the plan should place them early.

## Done when

- Each of the six steps maps to one or more impl leaves.
- Each impl leaf states its inputs, its outputs, its test seam and its done criteria.
- The first impl leaf builds the catalogue importer and the source manifest.
- Each impl leaf requires a review of software behaviour and of faithfulness to the sampled passages.
- A final leaf assembles the completion report that `docs/milestones/vertical-slice.md` specifies.

## Notes

- The extraction quality of most PDFs is unknown. A prototype leaf can probe extraction before the plan commits to three books.
- The three books must differ in their explanatory approach. Their selection rests on the catalogue and the document contents, with a recorded rationale.

## Decisions (running log)

- The whole slice is the first useful increment, because the human asked for it as the smallest milestone. The plan keeps the full acceptance of the root brief.
- The plan cuts nine ordered siblings at the root. No group has a separate subgoal with shared new context, so no child node earns a level.
- `catalogue-manifest` also builds the research-artifact store and its dependency records. Every later stage writes through the store, and step 6 needs records in every stage.
- `extraction-probe` selects the three books before extraction starts. The extraction quality of most PDFs is unknown, and the selection needs observed contents.
- Step 3 splits into `episode-analysis` and `pattern-report`. The model boundary and the interpretation records fill one session, and discovery and the report fill another.
- `pattern-report` comes before `corrections`, because a correction must show its effect on derived results.
- Review leaves are cut lazily. Each producer cuts `review-<slug>` as its last act, and each review checks the software and the faithfulness to sampled passages.
