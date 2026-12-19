# Step0130 — Independent component configuration

Accepted on DEV on 2026-12-09. Issue #700, PR #712, Change 0330.

## Delivered

Two independent plate components share a geometry authoring helper. Each
has one named Box creation feature. Existing feature(), component.feature()
and configure() calls define four saved rows without a component pattern.
The accepted extension permits a named single direct Box body as an
explicit configuration column; automatic cut switches and initially
suppressed cuts retain their existing contract. No new public method,
runtime upgrade or architecture change.

The SolidCraft design was saved, reopened, switched through all rows and
restored to Front. The published public-model evidence records:

| Row | Closed bodies | Total volume (mm³) | Total mass (g) | BOM |
| --- | ---: | ---: | ---: | --- |
| Front | 2 | 48000 | 376.8 | Screen, FrontPlate |
| Rear | 2 | 48000 | 376.8 | Screen, RearPlate |
| Both | 3 | 56000 | 439.6 | Screen, FrontPlate, RearPlate |
| None | 1 | 40000 | 314 | Screen |

Screen bounds are (-40,-5,-25) to (40,5,25) mm. The plates occupy Y=7..9
and Y=-9..-7 mm respectively. Definition and occurrence records persist
when their only body is suppressed. Independent suppression of linked
occurrences of one shared definition remains outside this scope (#705).

## Qualification

| Gate | Run | Result |
| --- | --- | --- |
| Direct SolidCraft feasibility | 48151080072 | Passed |
| Focused public model | 48155762925 | 92 selected cases passed, 44.8 s CAD tests |
| Final Ready | 48157784215 | All five layers passed, 95.4 s CAD tests |
| Permanent | 48244667195 | All five layers passed, 99.2 s CAD tests |

Permanent counts: 1656 unit, 164 integration, 543 SolidCraft and 384
tooling cases passed; two tooling skips. Static and documentation checks
passed. The permanent runner executed a fresh qualification because
reuse was declined: previous runner identity was not equivalent.
Measured permanent qualification duration: 156.15 s. Four batch
containers, 818 CLI launches, 840.06 cumulative CLI seconds.

Final Ready head a8570f871e8f60d5773a4609e3acb2853385d70b, base
dded55b95c006d2ec6273924a5209269c0935e43. Governed squash merge
f8c6121c35adb67c94fc561f1ccd20356825d5fb. Permanent evidence
335a3b7ff27b9e28094a84803dcaf8846680a0a8, current/step0130.
Manifest source matches the accepted merge, all gates passed, and the
public-model measurements and four logical test IDs were inspected.
Agent publication and Pages request passed; actual Pages and Extended
results are independent and are not asserted here. No MAIN promotion.

The rejected pattern experiment's snapshot/step0130
54b90f608bc153d68d276e03a43d355b2fb89919 remains unchanged. It is
historical rejected evidence, not the corrected implementation.
The corrected acceptance is recorded by the current evidence and this
review; no archive tag was rewritten and no additional step was allocated.

## Iteration account

The initial pattern route was rejected because it could not independently
suppress the original placement. The maintainer redirected the design
to ordinary suppression of independently authored geometry. The initial
Git tree request failed; validated blob identities and a nonempty tree
resolved it. The first public implementation failed formatting and
architecture checks, then a screenshot call failed after the first row
passed. Corrections retained the geometric assertions. STEP round-trip
checks were unnecessary and removed at maintainer direction. The final
focused run passed before full qualification.

A parallel DEV update made the earlier Ready run stale. Synchronization
retained all five unrelated file changes, then exact-base Ready passed.
The merge command was issued on the next available work session on
December 9. There was no unattended development overnight. CI elapsed
durations are recorded above; continuous productive work time was not
measured and the requested 30-minute work batches were not achieved.
Avoid unnecessary export/import checks and stale-base qualification
through earlier scope review and coordinated integration.

## Follow-up

S131 (#702) owns the specification and verification audit. Start from
functional specifications and actual modeling problems, not the
historical repository bootstrap requirements. Retire that obsolete
requirements layer from current product traceability and keep historical
snapshots intact. Use clear engineering English; name the actual CAD
system, operation, CAD model, drawing or measured geometry instead of
vague execution terminology. No new registry or qualification gate.

## Execution efficiency and improvement

### Historical performance comparison (19 December 2026)

| Measurement | [S129](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0129/manifest.json) | [S130](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0130/manifest.json) |
| --- | ---: | ---: |
| Full qualification (s) | 182.9 | 196.7 |
| CAD phase (s) | 116.4 | 123.6 |
| CAD cases | 541 | 542 |
| CAD workers | 4 | 4 |
| CLI launches | 814 | 818 |
| Tooling (s) | 21.9 | 26.7 |
| Unit (s) | 8.3 | 9.4 |
| Source integration (s) | 2.4 | 2.7 |

Qualification was 13.8 s longer; CAD was 7.2 s longer. The CAD inventory changes by 1 cases and 4 launches; inspect the added geometry and replay work rather than treating case count as a cost model. The largest recorded CAD case costs were `test_native_composed_seat_on_orthogonal_arms` (20.0 s) and `test_hub75_exact_seam_loft_and_saved_edits` (11.5 s). The timings are from separate hosted executions, not a causal benchmark; counts come from the corresponding backend JUnit inventories. No additional active work or interruption duration is inferred.

**CAD workload by exact JUnit identity.** 541 common cases: 426.3 → 451.1 summed case-seconds; 1 added identities (1.2 s), 0 removed (0.0 s). Median matched-case time ratio 1.06 across 541 cases lasting at least 0.1 s in both reports. Largest added-identity module costs: `test_native_configuration` (1 cases, 1.2 s). These are [predecessor](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0129/tests/backend.xml) and [current](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0130/tests/backend.xml) case observations, not parallel wall time or proof that renamed cases added new coverage.
