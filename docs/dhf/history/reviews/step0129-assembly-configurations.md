# Step0129 — Assembly configuration examples

Accepted on DEV 2026-12-08. [Issue #693](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/693),
[PR #694](https://github.com/brainboxemb/lib.py.cad.cbpf/pull/694), Change 0325.

## Functional result and compatibility

Ported the production SCPF example at
538faa7e999b5b40c111d1a7c105bbceb15c7ce5 to the existing CBPF Assembly,
Component, Parameter, at and configure API. The screen is 80 x 10 x 50 mm;
the plate is 80 x 2 x 50 mm. The Front, Rear, Below and Service rows
change its Y/Z position. One saved native design can switch all four
rows and return to Front without rebuilding Python. Verification checks
two closed physical bodies, independent bounds and volumes, stable
occurrence identities, matching native table and row previews.
No new public API or runtime implementation, engine upgrade or
architecture change.

## Verification and release evidence

| Gate | Run | Result |
| --- | --- | --- |
| Focused candidate | 48130449688 | 90 selected native, all source layers and eight owners passed |
| Full draft | 48131096077 | All five layers passed |
| Initial Ready | 48132029859 | Passed by exact draft reuse; base subsequently advanced |
| Final Ready | 48132490607 | All five layers passed on refreshed base |
| Permanent | 48136880942 | All five layers, evidence, archive and agent publication passed |

Permanent: 1656 unit, 160 integration, 541 primary native and 371 tooling
tests passed; two tooling skips. Static and documentation checks passed.
Final Ready native wall time 151.8 s; permanent native wall time 116.2 s.
The permanent run executed freshly; the earlier draft reuse is not
claimed as permanent evidence.

Final Ready head 7477db2db477337ec882ccef43fb957bb31d187e on
base 2448bcda04783298492904aef185acadf68cbb44.
Governed squash merge 8a43457373ae607b74409e78d332df51fdcd4005.
Permanent evidence 697060052369b44c78f13bf5dc7bd97cb15fa28a;
snapshot/step0129 0f415216a40d7dca447a307b3927acda49a88aa3.
Git confirms the accepted source and snapshot have identical tree
9f2accacf64e085b9dbae0869fcb82834bf291b6, and the archive commit
records the accepted source and evidence. Agent publication and Pages
request succeeded; actual Pages and Extended outcomes are independent
and not asserted here. No MAIN promotion.

## Execution efficiency and improvement

The focused candidate initially used the wrong collection key and
then lacked a complete Given/When/Then test contract. Both were
corrected without weakening geometric assertions. The first Ready
result became stale when I005's Markdown-only design merged.
The branch was synchronized and requalified at the exact DEV base.
The final closeout began at approximately 18:59 UTC, merge completed
around 19:00 UTC, permanent qualification completed at 19:03:50 UTC,
and archive success was verified at 19:08 UTC. These are elapsed
checkpoints, not measured continuous productive labor. No claim of
a 30-minute continuous work batch.

The initial feasibility review was too narrow: it inspected direct
occurrence operations and the configuration column schema but missed
feature-owned component placements. The maintainer pointed out this
distinction. Pinned SolidCraft 0.57.0 source
7e2995b7b28dc8bde00ff9159c191839a95634f6 implements
inactive_pattern_occurrences in crates/doc/src/assembly.rs.
Its test inactive_component_patterns_keep_their_occurrences_and_joints
checks physical body count, mass membership, assembly solve and
restoration of copy identity after suppressing the Pattern feature.
Direct occurrence.copy is not a timeline creation feature. A component
pattern leaves its seed active, so these upstream source assertions
do not establish independent Front/Rear/Both/None for one shared plate.
The earlier broad claim of native unavailability is withdrawn.
No new CBPF native suppression experiment was performed.

### Historical performance comparison (19 December 2026)

| Measurement | [S128](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0128/manifest.json) | [S129](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0129/manifest.json) |
| --- | ---: | ---: |
| Full qualification (s) | 184.6 | 182.9 |
| CAD phase (s) | 116.8 | 116.4 |
| CAD cases | 540 | 541 |
| CAD workers | 4 | 4 |
| CLI launches | 812 | 814 |
| Tooling (s) | 22.0 | 21.9 |
| Unit (s) | 8.3 | 8.3 |
| Source integration (s) | 2.4 | 2.4 |

Qualification was 1.7 s shorter; CAD was 0.5 s shorter. The CAD inventory changes by 1 cases and 2 launches; inspect the added geometry and replay work rather than treating case count as a cost model. The largest recorded CAD case costs were `test_native_composed_seat_on_orthogonal_arms` (20.2 s) and `test_hub75_exact_seam_loft_and_saved_edits` (11.2 s). The timings are from separate hosted executions, not a causal benchmark; counts come from the corresponding backend JUnit inventories. No additional active work or interruption duration is inferred.

**CAD workload by exact JUnit identity.** 540 common cases: 430.6 → 424.5 summed case-seconds; 1 added identities (1.8 s), 0 removed (0.0 s). Median matched-case time ratio 0.98 across 539 cases lasting at least 0.1 s in both reports. Largest added-identity module costs: `test_configuration_native` (1 cases, 1.8 s). These are [predecessor](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0128/tests/backend.xml) and [current](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0129/tests/backend.xml) case observations, not parallel wall time or proof that renamed cases added new coverage.


## Follow-up

Maintainer decision: close the accepted S129 position example and
transfer feature-owned placement feasibility to
[S130 #700](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/700).
Investigate the actual native placement-producing features, then prove
independent placements of one definition with physical body counts,
mass, BOM, STEP and stable identities across saved configurations.
Do not equate visibility or captured moves with occurrence creation.
The issue records the remaining proof gap, not an accepted API extension.
S130 also owns the fundamental specification and verification audit.
Coordinate with I006 before changing the active step.
