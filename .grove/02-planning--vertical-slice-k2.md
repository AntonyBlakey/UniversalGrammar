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
