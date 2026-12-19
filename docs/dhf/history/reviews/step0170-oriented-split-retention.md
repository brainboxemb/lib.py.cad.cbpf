# S170 — Terminal oriented Split retention

Date: 2026-12-15 UTC. Change 0439, PR #1077, issue #1044.

## Functional result and compatibility

The existing Shape.split accepts keyword-only keep=Keep.BOTH,
Keep.POSITIVE or Keep.NEGATIVE relative to the oriented plane normal.
The default intent and complete partition behavior are unchanged.
One-sided retention is qualified for exclusive unannotated Box and
relative Move histories, including supported shared component definitions.
All Split results remain terminal. No scalar continuation, general
concave side membership or positive/negative result accessor is accepted.

Keep is a shared neutral enum; SplitIR preserves exact plane and source
identity. The SolidCraft adapter validates the two-piece partition and
owner membership, removes the opposite observed piece with a managed
feature, and commits the retained material through the existing execution
ledger. No extra registry or engine-specific neutral selector. No change
to MAIN, production Forge, runtime or consumer models.

## Verification and release evidence

| Check | Result |
| --- | --- |
| Candidate head | db21f31a8a4b61bcd257d9c236359061a508d215 |
| Focused | 49501648047, passed |
| Full Ready | 49502005142, passed |
| Accepted DEV | 678f8e04841fa7d738ea9b17aff100baaf5b76d3 |
| Permanent primary | 49503180832, fresh execution, backend 367.1 s |
| Counts | 2217 unit, 498 source integration, 539 tooling, 7 architecture, 871 measured SolidCraft |
| Published evidence | 51d43defac4400c73b0785602fd6ac92b43b2666 |
| Immutable archive | snapshot/step0170, 70d06091508de4aad5889d18db336c24f543227e |
| Extended | 49504800865, passed |

All 4132 counted tests passed in Ready and permanent execution.
The tested merge, accepted source and archive trees are identical:
eaf3933aba6182708d6f8b5e9832507e4f65d583. The archive explicitly records
the accepted source and evidence revision.

## Execution efficiency and improvement

### Historical performance comparison (19 December 2026)

| Measurement | [S169](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0169/manifest.json) | [S170](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0170/manifest.json) |
| --- | ---: | ---: |
| Full qualification (s) | 446.9 | 458.4 |
| CAD phase (s) | 356.1 | 367.1 |
| CAD cases | 864 | 871 |
| CAD workers | 4 | 4 |
| CLI launches | 1054 | 1055 |
| Tooling (s) | 44.2 | 45.5 |
| Unit (s) | 13.4 | 14.3 |
| Source integration (s) | 4.3 | 4.5 |

Qualification was 11.5 s longer; CAD was 11.0 s longer. The CAD inventory changes by 7 cases and 1 launches; inspect the added geometry and replay work rather than treating case count as a cost model. The largest recorded CAD case costs were `test_combined_worktop_saved_geometry` (25.1 s) and `test_native_composed_seat_on_orthogonal_arms` (19.7 s). The timings are from separate hosted executions, not a causal benchmark; counts come from the corresponding backend JUnit inventories. No additional active work or interruption duration is inferred.

**CAD workload by exact JUnit identity.** 864 common cases: 1150.1 → 1183.2 summed case-seconds; 7 added identities (13.1 s), 0 removed (0.0 s). Median matched-case time ratio 1.02 across 862 cases lasting at least 0.1 s in both reports. Largest added-identity module costs: `test_adapter_split_retention_replay` (6 cases, 12.5 s); `test_public_split` (1 cases, 0.6 s). These are [predecessor](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0169/tests/backend.xml) and [current](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0170/tests/backend.xml) case observations, not parallel wall time or proof that renamed cases added new coverage.

Corrected format, symbolic API default, dependency inventory and
generated public geometry inventory errors during candidate qualification.
No gate or measured assertion was weakened. Full Ready backend took
246.8 s. The owner-policy merge was accepted without a second approval.
The existing permanent reuse gate declined reuse of the Ready inventory,
so fresh qualification ran. Permanent run began at 09:01:06 UTC; archive
was recorded at 09:10:45 UTC. No claim about total productive elapsed time.

Independent work during CI: #1074, run 49502570293, ten measured cases
including both retained-side Move controls and invalid-plane recovery.
The proposed Move-only continuation needs explicit transitive guards.
#1075, run 49502166018, six overlapping scaled Boolean controls passed.
Runs 49502751617 and 49503010010 exposed different disconnected Join
and empty Intersect behavior; their original oracles remain. Separate
boundary controls 49504098607 passed: one body can contain two disconnected
shells; an empty intersection reports an error and recovers when overlap
returns. No public extension is accepted from these research results.

The shared-definition Move extension in #1074 initially failed because
the test reused its Boolean mode variable for an occurrence reply;
the resulting expected displacement was edited in the no-Move control.
Correct that variable collision without changing the geometry oracle.
The rerun is separate from the S170 acceptance.

Next: bounded retained-side Move before general disjoint side references.
Preserve the complete partition boundary and backend-independent IR.
Improve cheap preflight for format, test-description and documentation
inventories before expensive qualification.
