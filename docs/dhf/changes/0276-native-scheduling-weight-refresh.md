# Change 0276 — Refresh measured native-worker scheduling weights

Refs #374 (T10), accepted S116. Existing three-worker longest-first scheduling
uses module seconds from S87; 22 of 100 current primary modules fall back
to test counts. The S116 estimated loads are 143.133/143.195/143.125, but
actual worker elapsed times are 108.076/110.275/137.667 s. The last worker
determines native wall time, so update the measured data, not the scheduler,
test scope, worker count, runtime or test assertions.

## Exact inputs and method

Read accepted S115 source 9f75c238 (permanent run 47789764267) and S116 source
a0ad4a96 (47802869980), both SolidCraft 0.57.0 / Docker v0.3.13, from immutable
retained evidence at build/dev commit 6679dab108674d6f9d8dcdcf4aab2ac23f398cee.
Validate full primary passing provenance and exact JUnit identities against
each manifest and model-selection inventory. Both have 100 selected modules,
508 and 512 cases. Sum passing JUnit case durations per unique basename.
Use the mean of both runs for modules with the same case inventory (including
the three approved source-path moves); use S116 for the changed sheet
continuation module (15 → 19 cases). Round to milliseconds, retain the
seven historical-only weights without modification. Keep schema 1 and
existing fallback for genuinely new modules.

## Observed and modeled loads

S115 observed summed case seconds per worker: 129.063 / 133.099 / 150.905.
S116: 107.021 / 109.036 / 136.384. Existing partition is reproduced exactly.
Using S115 times to partition S116 gives modeled 122.696 / 116.561 / 113.184;
using S116 times for S115 gives 132.699 / 133.681 / 146.687.
The proposed refreshed table models S115 at 132.966 / 137.417 / 142.684
and S116 at 119.570 / 119.132 / 113.739. These are replayed sums of measured
case durations, NOT observed wall-clock speedups. Contention and run-to-run
variance remain. Do not infer native engine acceleration.

## Acceptance and rollout

1. Preserve all 100 active primary module identities, full selected node
   inventory, omitted/extended/retired scopes and all test/VER links.
   Only the weight JSON and this record change.
2. Run focused source checks, then exact full primary qualification and
   compare actual worker timings and exact evidence to S116. No timing
   threshold blocks correctness; report any imbalance or regression.
3. Coordinate post-archive infrastructure maintenance or next compatible
   modeling acceptance; never rewrite the S116 tag or passing evidence.
   Keep the test migration #610 independent.
4. Reassess weights after significant runtime or inventory changes.
   Automated weight refresh would be a separate reviewed workflow design.

## Observed primary qualification — PR #612

Read-only run 47807948326, tested merge
`fa2a4b4f9f935b6f7d478a3dfcd0c798fa9fd76e`, passed all five primary gates.
Compared its artifact 16054282557 directly against accepted S116 artifact
16051492996 (run 47802869980). Both manifests are clean, nonexploratory
passing primary evidence for their respective exact source revisions.

| Metric | Accepted S116 | Candidate |
| --- | ---: | ---: |
| Worker 1 elapsed (s) | 108.076 | 113.922 |
| Worker 2 elapsed (s) | 110.275 | 115.853 |
| Worker 3 elapsed (s) | 137.667 | 113.838 |
| Native worker-stage wall time (s) | 140.478 | 118.617 |
| Worker elapsed spread (s) | 29.591 | 2.016 |

Observed wall-time reduction: 15.6%; worker spread reduction: 93.2%.
These are separate runner executions, not a controlled benchmark.

Exact structured comparisons, independent of interleaved console logs:
JUnit classname/name/outcome multisets equal for all 1526 unit, 95
integration, 512 native, five static, one docs and one API contract cases.
Model-selection JSON (529 collected, 512 selected, 17 omitted, 14 retired)
and all 956 review inventory records are identical. Specification JSON,
278 logical TEST declarations, 615 expanded TEST/VER/node/status/native
relations, 256 diagnostic node/status/native records and both source
verification collection node lists are identical. Worker report paths,
trace hashes, timings and revision metadata are deliberately not identity
keys. No claim of byte-identical native artifacts.

Tooling inventory differs from the frozen baseline because the candidate
includes DEV maintenance at 7d4ecf50 (#550): 443 to 456 passed, 13 skipped
in both; two old Pages test nodes replaced by parameterized equivalents,
plus new archive/Pages checks (15 added nodes). Git compare against
7d4ecf50 shows only this record and the weight JSON changed by #612.
The documentation correction and this evidence record require fresh
exact-head qualification before incorporation; retain frozen S116.
