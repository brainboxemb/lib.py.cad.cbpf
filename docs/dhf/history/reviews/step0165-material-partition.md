# S165 — Editable complete material partition

Date: 2026-12-14 UTC. Change 0434, PR #1046, issues #947/#1044.

## Functional result and compatibility

`Shape.split(plane)` consumes one exact current material source and
retains the complete terminal partition, with a standard or transformed
owner-local plane. Supported sources are the bounded box and single
closed supported XY profile extrusion histories, including relative
moves. Parameter changes can alter the number of resulting bodies;
the observed initial count is not a public result contract. Independent
roots and supported linked definitions retain ownership and placement.
The result is terminal, with no scalar datum, individual selector,
keep mode, subsequent scalar feature or arbitrary source history.
MitCAD explicitly refuses this operation.

The implementation reuses Shape, the owner collection, neutral SplitIR,
construction-plane expressions, planned commands and the existing
BodyExecution material ledger. One managed SolidCraft split feature
produces the material partition. Exact response effects and independent
owner inventory are validated before committing the material ledger.
No new registry, backend identity in IR, synthetic cutting geometry,
production SCPF changes, runtime upgrade or consumer migration.

## Verification and release evidence

| Check | Result |
| --- | --- |
| Ready | 49340599061, exact head 464726f3f6dd00fe1d689a4bfcf999cd24e0b7d6 |
| Accepted DEV | fe3ee09f0051c91aac3b95f0dd2fa18bf2dbd5c8 |
| Permanent primary | 49342210523, fresh execution, 273.1 s, backend 207.5 s |
| Permanent counts | 2137 unit, 490 source integration, 539 tooling, 7 architecture, 801 measured SolidCraft |
| Published evidence | 5e781f82865842a2c5815ba0836ee33d224da2ba |
| Immutable archive | snapshot/step0165, f0983202af881b3c55e17746741d42a2b79a5a0a |
| Extended | 49343484167 requested independently; status not asserted |

Ready took 333.3 s (backend 250.1 s). All 3974 counted cases passed
on both the Ready and permanent revisions. The archive job checked
out the exact accepted source and published the named immutable tag;
its commit message binds the source and evidence above.
The public example, translated plane, changing U-stock cardinality,
editable plane angle, invalid edit/recovery, linked definition and
file/memory authoring cases passed. The geometry oracles independently
check piece volumes, bounds, closed solids and unrelated witnesses.
Exact saved feature identity is checked during replay.

## Execution efficiency and improvement

### Historical performance comparison (19 December 2026)

| Measurement | [S164](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0164/manifest.json) | [S165](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0165/manifest.json) |
| --- | ---: | ---: |
| Full qualification (s) | 395.1 | 271.6 |
| CAD phase (s) | 308.1 | 207.5 |
| CAD cases | 796 | 801 |
| CAD workers | 4 | 4 |
| CLI launches | 1049 | 1050 |
| Tooling (s) | 41.6 | 28.4 |
| Unit (s) | 12.7 | 8.4 |
| Source integration (s) | 4.2 | 3.1 |

Qualification was 123.5 s shorter; CAD was 100.6 s shorter. The CAD inventory changes by 5 cases and 1 launches; inspect the added geometry and replay work rather than treating case count as a cost model. The largest recorded CAD case costs were `test_combined_worktop_saved_geometry` (15.6 s) and `test_native_composed_seat_on_orthogonal_arms` (12.0 s). The timings are from separate hosted executions, not a causal benchmark; counts come from the corresponding backend JUnit inventories. No additional active work or interruption duration is inferred.

**CAD workload by exact JUnit identity.** 796 common cases: 1025.3 → 714.9 summed case-seconds; 5 added identities (4.5 s), 0 removed (0.0 s). Median matched-case time ratio 0.72 across 791 cases lasting at least 0.1 s in both reports. Largest added-identity module costs: `test_adapter_split_replay` (4 cases, 4.3 s); `test_public_split` (1 cases, 0.3 s). These are [predecessor](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0164/tests/backend.xml) and [current](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0165/tests/backend.xml) case observations, not parallel wall time or proof that renamed cases added new coverage.

Early feedback identified import/format issues and an exact adapter
dependency declaration. A genuine planner failure requested a scalar
centre from a material collection; lowering the partition before scalar
position resolution corrected it. The original scalar-datum refusal
and architecture assertions were retained. All exact-head Ready checks
passed before the owner-account /merge comment. The trusted policy
confirmed the squash; permanent execution ran freshly. No additional
approval was requested for this ordinary authorized DEV integration.

S164 review and S165 design were integrated before implementation, but
the current plan's top-level step table still named S164 as a candidate.
This retrospective reconciles the plan and design log without modifying
the archived source. The complete prior failed-run inventory and exact
productive elapsed time are not independently measured.

Follow-up: #1036 adds four convex half-space retention research cases,
and #1038 adds two selected-corner machining relief cases. Neither
new result has been observed yet. The side ownership proposal is
on #948. Keep the general dynamic side/participant limitation (#1032)
and logical member identity (#1030) open. Scale has independently
measured fixed scalar feasibility; avoid coupling it to unproven
dynamic side support. No dependent product implementation is claimed
by this review.
