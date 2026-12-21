# S133 — Signed principal axis directions

## Outcome

Accepted on DEV in #744, Change 0344, issue #741. `-Axis.X`, `-Axis.Y`
and `-Axis.Z` return the existing negative unit Vector. Positive Axis
members, serialized values and operations requiring a principal Axis
are unchanged. The existing explicit Vector path handles arbitrary
directions. The drilling composition example demonstrates opposite
directions without changing its expected IR.

Production SCPF at `92a32a8d08ae7dd50579a19f72edfaf21c3ce5f9`
has the positive Axis enum. Signed shorthand is a CBPF extension, not
a change to SCPF. No backend code, command protocol, geometry or
qualification inventory was changed. The only new architecture edge
is the approved Axis-to-Vector dependency within shared geometry.

## Qualification

| Check | Ready | Permanent DEV |
| --- | ---: | ---: |
| Unit | 1680 passed | 1680 passed |
| Integration | 164 passed | 164 passed |
| SolidCraft | 544 passed | 544 passed |
| Tooling | 438 passed, 2 skipped | 438 passed, 2 skipped |
| Static and API/documentation | Passed | Passed |

All 12 new unit cases passed, including signed-axis equivalence through
the existing operations. All four affected infrastructure modules passed
on the final unchanged source draft 48275378931. No extra SolidCraft
test was introduced to prove Python shorthand.

- Ready: [48275783636](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48275783636).
  Exact head `10292a4389c6078bc8d50c09190dd5a62627de7c`,
  base `53cd6b814ff175502c0eef64117025acab0606ea`, tested merge
  `da1a04489befa4ead62986c2d537ff3471d8744f`.
- Accepted DEV source: `3555e92d0377154c0b580289580f858210fa4173`;
  owner-policy squash, not a direct API merge.
- Permanent: [48277546828](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48277546828).
  Primary qualification, archive, agent publication and Pages request passed.
- Extended: [48278500546](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48278500546) passed.
- Accepted evidence: `9bf6b4bc08e5d2f462d07adf8a87c7bd37853b6a`.
- Immutable snapshot `snapshot/step0133`:
  `e516b0b0abac87a47db8391dfc7f788f4bbbefd6`; the archive commit
  explicitly records the accepted source and evidence.

## Efficiency

Final diff against accepted I017 DEV: 12 files, 332 additions and
34 deletions. Product implementation: seven added lines. Unit test:
125 added lines; architecture dependency check: one line replaced;
example: four lines replaced. The remaining 195 additions and 29
deletions are API, specification, verification, change/plan/design
records and the milestone setting. The change record alone is 145
added lines; much of it records iterations rather than design.
The documentation and iteration cost is disproportionate to this
small extension. Keep required contracts but prefer concise records
and one complete impact audit.

| Draft run | Runner | Outcome |
| --- | ---: | --- |
| 48269417241 | 0.9 s | Formatting failed |
| 48271874175 | 14.6 s | Architecture allowlist failed |
| 48272103925 | 24.3 s | Passed |
| 48274963081 | 26.8 s | Passed; final selector audit and step |
| 48275378931 | 32.8 s | Passed; I017 base reconciled |
| Total | 99.4 s | Zero SolidCraft launches |

The five draft primary jobs consumed 190 job-seconds; twenty
independent module jobs consumed another 697 job-seconds. All module
jobs passed. Selection-job time was not included. Runner durations,
job durations and elapsed human time are different quantities.

| Full qualification | S132 | S133 |
| --- | ---: | ---: |
| Ready runner | 202.4 s | 212.1 s |
| Ready SolidCraft phase | 124.0 s | 131.3 s |
| Permanent runner | 156.2 s | 244.5 s |
| Permanent SolidCraft phase | 97.5 s | 153.2 s |

S133's Ready and permanent runners consumed 456.6 seconds in total;
all seven qualification runners consumed 556.0 seconds. The Ready
primary job log spans about 240.6 s; permanent job log about 324.5 s.
Each full run used four batch containers and recorded 819 CLI launches
(not test cases). Both retained 544 SolidCraft cases. Backend session
wall times were 131.1 and 152.9 s. The permanent reuse candidate was
located but explicitly declined as not an ordinary complete modern
primary inventory; a new milestone is outside the current ordinary
adoption scope. The required complete permanent execution ran.
The two measured full runs are not a controlled performance comparison;
no regression cause is asserted from elapsed times alone.

## Work and process review

S132 closed at 09:15:11 UTC; S133 draft opened at 09:18:38.
Ready requested at 09:55:32, completed at approximately 09:59:39;
permanent job started at 10:05:49 and the archive tag was created
at 10:11:40. Elapsed time from S132 close to S133 archive was about
56.5 minutes. This spans distinct interaction sessions, I016/I017
coordination and CI. The earlier continuation gap and the interval
between Ready completion and the next interaction are not measured
productive work or CI queue time. Complete per-run queue times and
active agent work time are unavailable.

Avoidable agent mistakes: formatting was not checked before the first
draft; the exact shared architecture import rule and Edges.parallel
consumer were omitted from the first impact review. Batch all such
checks before the first draft. I017 synchronization was required
because the test track owned its acceptance boundary. During its
qualification and S133 acceptance, prepare S134 from the actual
Flex Bench Dog model and current selector implementation. The
independent geometry probe confirmed the cut selection need; see
#752. No dependent product implementation was started before the
accepted S133 archive.

Five drafts for seven lines of product code is excessive. Focused
source feedback prevented exploratory CAD overhead, but repeated
module setup, incomplete first-pass audit and duplicate final
qualification remain important cost items. Follow #749 for exact
classification/module selection and #623 for qualification reuse;
do not weaken full acceptance or add a new measurement system.

## Follow-up

Catalog screw-seat adoption is independent. S134 (#752) has been
approved to investigate exact cut-created contour edge selection.
The S133 retrospective and plan update are Markdown-only; no
republishing or rewriting of the accepted snapshot is requested.

## Execution efficiency and improvement

### Historical performance comparison (19 December 2026)

| Measurement | [S132](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0132/manifest.json) | [S133](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0133/manifest.json) |
| --- | ---: | ---: |
| Full qualification (s) | 156.2 | 243.6 |
| CAD phase (s) | 97.5 | 153.2 |
| CAD cases | 544 | 544 |
| CAD workers | 4 | 4 |
| CLI launches | 819 | 819 |
| Tooling (s) | 21.8 | 38.2 |
| Unit (s) | 7.0 | 12.1 |
| Source integration (s) | 1.9 | 3.4 |

Qualification was 87.4 s longer; CAD was 55.7 s longer. The CAD case and launch counts are unchanged; the elapsed difference is not explained by inventory growth. The largest recorded CAD case costs were `test_native_composed_seat_on_orthogonal_arms` (26.5 s) and `test_hub75_exact_seam_loft_and_saved_edits` (14.2 s). The timings are from separate hosted executions, not a causal benchmark; counts come from the corresponding backend JUnit inventories. No additional active work or interruption duration is inferred.

**CAD workload by exact JUnit identity.** 520 common cases: 352.0 → 551.1 summed case-seconds; 24 added identities (11.9 s), 24 removed (6.7 s). Median matched-case time ratio 1.59 across 508 cases lasting at least 0.1 s in both reports. Largest added-identity module costs: `test_body_copy_native` (8 cases, 3.4 s); `test_presentation_native` (6 cases, 2.6 s); `test_revolve_native` (3 cases, 2.4 s). These are [predecessor](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0132/tests/backend.xml) and [current](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0133/tests/backend.xml) case observations, not parallel wall time or proof that renamed cases added new coverage.
