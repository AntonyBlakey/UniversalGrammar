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

## Decisions (running log)

The fixture tests drive the whole pipeline through the stage commands, in `tests/pipeline.py`. A scripted model boundary builds each answer from the ids in its request. It needs no recorded answers, so it fits any extraction of the fixture books. A test kills a stage for real with SIGKILL, in a child process. It kills at three points of a store write: during a payload file, before the rename into place, and before the `latest` pointer moves.

The survey found one gap. A reused artifact did not move the `latest` pointer of its name, and four stages read their upstream run through that pointer. A kill between the rename and the pointer update, or a return to earlier inputs, left a later stage on the wrong upstream run. The fix is `ArtifactStore.reuse`, which finds an artifact and moves its pointer. Every stage now reuses through it. The attempt loops for model responses keep `find`, because they only look for a stored response.

Model responses keep their narrow code version, which covers `urg.model` only. A code change elsewhere therefore rebuilds the stage artifacts but makes no new model call. This is the intended behaviour, because a response depends on the request and the model, not on the code that parses it. It does not save the model calls after this leaf's change to `urg/store.py`, because each response also names its extraction by key. The entry below records that.

The transcript runs the restart on the real store. It runs the kill, the corruption, the correction and the weight change on APFS clones of the store. The real store therefore keeps only the results of the real inputs.

- 2026-11-18. A reused model response now moves its `latest` pointer too. No stage reads that pointer, but one rule then holds for every artifact: `latest` names the artifact that the most recent run used. The test of a return to earlier inputs checks this rule over every artifact name.
- 2026-11-18. A killed write leaves its directory in `staging/`. The store never reads `staging/`, so the directory cannot be accepted as an output. Nothing removes it, so it costs disk space only. This leaf does not add a clean-up step, because the claims concern acceptance, not space.
- 2026-11-18. `task pipeline` runs the stage tasks in order: catalogue-manifest, chapter-extraction, episode-analysis, corrections, pattern-discovery, weighted-report. It adds no logic. Each stage decides reuse from its dependency records.
- 2026-11-18. The change to `urg/store.py` makes every stored output stale. Each stage hashes its import closure into its code version, and `urg/store.py` is in every closure. The chapter extractions get new keys. Each analysis response names its extraction by key, so each response misses too. The transcript therefore starts with a real run of every stage: three analysis calls and one discovery call. The rule is conservative by design, and this leaf keeps it.
- 2026-11-18. The new analyses give new interpretation ids, so correction `c001` targets an interpretation that the latest analysis no longer holds. The corrections stage refuses it and exits 1, so `task pipeline` stops there. This is the designed behaviour of the corrections leaf. A human or a reviewer must give `c001` a new target. This leaf does not do that, because the target needs a reading of the new analysis. The transcript runs the stage tasks one at a time and records each failed stage, so a refusal does not hide the later stages.
- 2026-11-18. The first full transcript run brought `data/` up to date with the real model. It wrote 3 analysis responses, 3 analyses, 1 discovery response, 1 discovery and the reports: 63 artifacts before, 76 after. The recorded transcript is a later run, so its S1 reuses these outputs and makes no model call. The shim now logs one line per call. It logged one line per line of arguments before, so a multi-line prompt counted as hundreds of calls.
