# Step0116 — Sheet consumer parity: completion review

Accepted 2026-12-07. [#594](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/594),
[#603](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/603),
[Change 0267](../../changes/0267-sheet-consumer-parity.md),
[PR #606](https://github.com/brainboxemb/lib.py.cad.cbpf/pull/606).
Times UTC; elapsed times are not measured active labor.

## Delivered and accepted

Three bounded library capabilities on SolidCraft 0.57.0 / runtime v0.3.13:

- Independent original-inclusive linear sketch patterns in one physical
  direct full-depth XY cut on flat stock, then native folding. Exact
  circle/slot centers, counts, analytic volume, sheet rule and bend survive
  native count edits and reopen.
- Multiple independent native sheet roots and ordinary solids in one
  functional component. Per-receiver linear history, final rigid local
  move/rotate, distinct sheet rules, flat patterns and linked occurrence
  identity persist through saved edits. No implicit fusion.
- Existing feature_suppress_when applied to an exact pre-fold flat cut,
  including initially absent direct construction, one automatic switch
  per document and shared linked definitions. Native timeline recording
  retains the exact cut without creating longer temporary stock; length
  edits restore it without Python replay.

Reuse existing public APIs, neutral intent, pattern/Boolean translators,
component placement and response identity contracts; no new public
syntax, no count zero. Production SCPF pin 538faa7e999b5b40c111d1a7c105bbceb15c7ce5
remains unchanged. Arbitrary sheet Booleans, forming after terminal body
placement, multiple independent automatic switches, broader configuration
combinations and semantic sheet edges remain outside this qualified scope.

Include exact #601 test migration payload at 3c1d87e3: all 20 replacement
blobs matched and three legacy paths were removed as intended. No product
changes from #601. Refresh against dev 91843912, preserving #602 independent
history infrastructure. Previous accepted S115 source, evidence and tag
remain immutable.

## Acceptance and evidence

Accepted dev source a0ad4a9671e7a16ed09b910b6077c0315fe8f391;
permanent evidence 6679dab108674d6f9d8dcdcf4aab2ac23f398cee on build/dev.
Immutable snapshot/step0116 = 516e7a0a8566bd3cfc1756946e321bea00ebd79c.
Candidate, accepted source and snapshot tree all
c40434ae236a95c73782fc02a404ad3a4b76a3c5. Archive parents are S115
snapshot 5664127525446fa4bc0b79365acf988a2e35e331 and exact accepted S116.
Agent publication and independent dev Pages request passed. No promotion to main.

| Gate | Exact run / source | Result |
| --- | --- | --- |
| Independent sketch patterns | 47794314347 / 6858772b | 1521 unit, 93 source, 509 primary native |
| Mixed native body owner | 47795667561 / 141105da | 1522 unit, 93 source, 510 native |
| Conditional cut | 47798312805 / ec45b6ac | 1522 unit, 95 source, 418 tooling, 512 native |
| Combined focused | 47800692395 / faa58cb3 | 1526 unit, 95 source, 443 tooling, 512 native |
| Final active-step PR | 47802119959 / faa58cb3 | All gates passed; same counts |
| Permanent primary and archive | 47802869980 / a0ad4a96 | All gates passed; 1526 unit, 95 source, 443 tooling, 512 native; exact archive |
| Extended | 47803763881 / a0ad4a96 | Passed independently; 3 native cases, 32.3 s native session |

Primary: 2576 passed across the four reported test categories, plus
separate static and API contract checks. 17 native cases remain omitted
by the existing primary/extended split; 13 tooling cases skipped.
Comparison of the 274 logged TEST identities against both independent
#601 and pre-integration S116 showed no missing or changed results or
case multiplicities. Four new linked TEST identities with six passed
cases; API preflight/generation/validation and traceability passed.
This comparison is of logged TEST results and exact payload blobs, not
a fresh per-case geometric diff of every old test.

Actual four-fold rail 50–2000 mm, complete-opening thresholds, linked
MFT assembly and three-group eight-body Latch are separate catalog
qualification on the accepted dev source (catalog #5 and #92).
Maintainer clarified that consumer qualification must follow, not
precede, accepted dev publication. Both consumer tracks received the
exact accepted pin after archive verification. No catalog geometry,
tolerances, reference STEP or published pin changed by S116. Any later
library defect belongs in a successor issue/step.

## Chronology and efficiency

| UTC | Event |
| --- | --- |
| 09:33:21 | Change-first S116 design commit |
| 09:35:03 | Draft PR #606 opened |
| 09:35–09:49 | Formatter and test sketch-binding failures |
| 09:52–09:57 | Independent patterns green |
| 09:57–10:08 | Mixed-body implementation and native qualification |
| 10:07–10:22 | Conditional sheet cut implementation, cheap-gate fixes and native qualification |
| 10:16–10:18 | API/verification contracts and rejection tests prepared independently |
| 10:29:34 | Integrate prepared contracts, current dev and #601 exact payload |
| 10:29:42–10:36:49 | Combined focused qualification passed |
| 10:38:14–10:41:57 | Final ready active-step qualification passed |
| 10:42:24 | Owner-authorized /merge requested |
| 10:42:39 | Policy squash to dev, candidate tree retained |
| 10:42:55–10:48:30 | Permanent qualification, evidence publication and exact archive |

Design start to archive: 75m09s elapsed; PR to archive: 73m27s.
Final ready run wall time 3m43s. Permanent dispatch to archive 5m35s.
No independently measured active labor duration. Seven failed draft runs
(47791452709, 47793464853, 47795429628, 47797271276, 47797426274,
47797804558, 47797988272) failed before native geometry: four format,
one missing bound sketch in a unit witness, one public-before-private
architecture violation, and one type mismatch. All corrected without
weakening assertions. No failed native geometry in the successful
bounded slices. Improve cheap preflight before pushing candidates;
prefer a verified local formatter/type/unit route where available.

Focused combined native session: one batch container, 257.0 s;
final ready: three containers, 107.7 s; permanent: three containers,
140.5 s. All three observed 798 CLI launches. These are observed
runner/session timings, not a controlled performance benchmark.
Use the normal active-step gate rather than treating draft serial
timing as the production baseline.

During qualification, completed independent contract preparation,
coordinated the test track, checked exact source/test blobs and prior
TEST relations, and prepared read-only S117 architecture/native
reference inventory (#597). The earlier suggestion to use a feature
PR consumer pin was corrected before handoff; avoid coupling library
acceptance to independent consumer work. Required final/permanent gates
and archive publication cannot be bypassed. Next: S117 audit before
semantic sheet edge selection #595; no unaccepted dependent
implementation was stacked.

## Execution efficiency and improvement

### Historical performance comparison (19 December 2026)

| Measurement | [S115](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0115/manifest.json) | [S116](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0116/manifest.json) |
| --- | ---: | ---: |
| Full qualification (s) | 266.7 | 268.9 |
| CAD phase (s) | 155.7 | 140.6 |
| CAD cases | 508 | 512 |
| CAD workers | 3 | 3 |
| CLI launches | 790 | 798 |
| Tooling (s) | 52.3 | 67.1 |
| Unit (s) | 8.8 | 8.3 |
| Source integration (s) | 2.1 | 2.0 |

Qualification was 2.2 s longer; CAD was 15.1 s shorter. The CAD inventory changes by 4 cases and 8 launches; inspect the added geometry and replay work rather than treating case count as a cost model. The largest recorded CAD case costs were `test_composed_cut_pattern_saved_edits` (17.4 s) and `test_native_composed_seat_on_orthogonal_arms` (15.1 s). The timings are from separate hosted executions, not a causal benchmark; counts come from the corresponding backend JUnit inventories. No additional active work or interruption duration is inferred.

**CAD workload by exact JUnit identity.** 477 common cases: 379.6 → 317.3 summed case-seconds; 35 added identities (35.1 s), 31 removed (33.5 s). Median matched-case time ratio 0.86 across 472 cases lasting at least 0.1 s in both reports. Largest added-identity module costs: `test_sketch_patterns_native` (7 cases, 13.5 s); `test_edge_groups_native` (21 cases, 8.2 s); `test_signed_extrusion_hole_native` (3 cases, 7.0 s). These are [predecessor](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0115/tests/backend.xml) and [current](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0116/tests/backend.xml) case observations, not parallel wall time or proof that renamed cases added new coverage.
