# resumability-k10


## Goal

Demonstrate that the pipeline resumes after an interruption and reuses valid completed outputs. Reuse depends on dependency records, not on the existence of output files.

## Context

Each earlier stage already writes dependency records. This leaf demonstrates the behaviour end to end and closes the gaps that the demonstration finds. Grove runs and resumes the sessions, and the Taskfile runs the pipeline. The leaf adds no orchestration layer.

- **Inputs.** The whole pipeline, from catalogue import to weighted reports.
- **Outputs.** Automated tests on fixtures and a recorded transcript of a run on the real data. Each test and each transcript section supports one claim below.
- **Test seam.** The stage commands, run on fixtures.

## Done when

- The dependency record of every stage names each input that applies to it. The inputs are these:
  - source identity
  - extraction code and configuration
  - schema version
  - analysis instructions and model configuration
  - interpretation versions and corrections
  - discovery settings
  - weight configuration
- A restart after a complete run repeats no valid work.
- A stage that is killed during a write leaves an output that the store does not accept. A rerun completes that stage.
- The store rejects an output that is incomplete or corrupted.
- A correction invalidates its dependants and nothing else.
- A change to the weights reuses extraction, analysis and discovery.
- The last act of the session cuts `review-resumability`. The review checks each claim against its test and its transcript.
