# S171 — Relative Move after oriented retention

Date: 2026-12-15 UTC. Change 0440, PR #1079, issue #1044.

## Functional result and compatibility

An explicitly retained positive or negative side of an exclusive
Box partition supports ordered relative Move using the existing method,
literal distances and editable expressions. Shared definition-local
construction is verified before occurrence placement. The neutral
partition and BodyMoveIR retain ordered source ownership. The SolidCraft
adapter requests exact owner and managed feature validation for this
restricted Move composition without changing the command wire format.
Complete Split remains terminal; other downstream operations and
independent side references are not accepted. No production Forge,
runtime or MAIN change.

## Verification and release evidence

| Check | Result |
| --- | --- |
| Candidate head | 96d5e099961f385911633f3e65031cbc178861d5 |
| Focused | 49509322340, passed |
| Full Ready | 49509659839, passed |
| Accepted DEV | 39aca410eca1c0a2344843b397a70819c153edf3 |
| Permanent | 49511250802, fresh execution, backend 219.2 s |
| Counts | 2223 unit, 500 source integration, 539 tooling, 7 architecture, 876 SolidCraft |
| Evidence | d9af01243934adcb415b3e117c5e9807bb0f9577 |
| Archive | snapshot/step0171, 54dd5727069b068433269068968e321f891273a2 |
| Extended | 49512419290, passed |

The tested merge, accepted source and archive trees are identical:
a7236b0761ceabfdb71a5683c68d8f69f660fa60. Total counted tests 4145.
The archive records its source and evidence revision explicitly.

## Execution efficiency and improvement

### Historical performance comparison (19 December 2026)

| Measurement | [S170](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0170/manifest.json) | [S171](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0171/manifest.json) |
| --- | ---: | ---: |
| Full qualification (s) | 458.4 | 284.3 |
| CAD phase (s) | 367.1 | 219.2 |
| CAD cases | 871 | 876 |
| CAD workers | 4 | 4 |
| CLI launches | 1055 | 1056 |
| Tooling (s) | 45.5 | 28.0 |
| Unit (s) | 14.3 | 8.8 |
| Source integration (s) | 4.5 | 2.9 |

Qualification was 174.1 s shorter; CAD was 147.9 s shorter. The CAD inventory changes by 5 cases and 1 launches; inspect the added geometry and replay work rather than treating case count as a cost model. The largest recorded CAD case costs were `test_combined_worktop_saved_geometry` (14.9 s) and `test_native_composed_seat_on_orthogonal_arms` (12.2 s). The timings are from separate hosted executions, not a causal benchmark; counts come from the corresponding backend JUnit inventories. No additional active work or interruption duration is inferred.

**CAD workload by exact JUnit identity.** 869 common cases: 1193.6 → 819.1 summed case-seconds; 7 added identities (7.3 s), 2 removed (2.7 s). Median matched-case time ratio 0.67 across 854 cases lasting at least 0.1 s in both reports. Largest added-identity module costs: `test_adapter_split_retention_replay` (6 cases, 6.8 s); `test_public_split` (1 cases, 0.4 s). These are [predecessor](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0170/tests/backend.xml) and [current](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0171/tests/backend.xml) case observations, not parallel wall time or proof that renamed cases added new coverage.

Corrected unused test variable, formatting, neutral ownership and
type narrowing before focused acceptance. Identified missing managed
Move feature identity and added exact material, ownership and feature
validation for the bounded continuation. No qualification gate or
geometry oracle was weakened. Permanent reuse was declined by the
existing inventory gate; fresh execution passed. The changelog was
corrected after archival by Markdown-only #1081 for S170 and S171;
future numbered entries must be checked before archival and preferably
included in the candidate. Existing snapshots were preserved.
Actual total productive elapsed time is unavailable.

Independent research during qualification: #1074 run 49510616416
passed eighteen oriented side cases including independent cut and
scale, retained Move and initially zero expressions. #1080 run
49509969336 passed 2221 unit and seven architecture tests for the
disjoint role ledger prototype. Both remain research only. Next,
independent side references require distinct semantic roles, shared
producer identity, owner accounting, neutral serialization and
measured replay. Keep the existing P3 then P4 then P5 priority.
