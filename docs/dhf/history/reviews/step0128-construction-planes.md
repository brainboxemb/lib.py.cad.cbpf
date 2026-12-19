# Step0128 — General reusable construction planes

Accepted on DEV 2026-12-08. [Issue #297](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/297),
[PR #687](https://github.com/brainboxemb/lib.py.cad.cbpf/pull/687), Change 0324.

## Delivered contract and architecture

Immutable owner-local construction plane values from `Plane.move()` and
`Plane.rotate()` can be reused by sketches and shape mirrors. Standard
planes and the existing explicit sketch frame contract remain compatible.
Owner-axis translations and ordered X/Y/Z rotations about the plane origin
retain scalar dependencies and units. Native construction-plane identity
is reused within each definition and isolated across independent definitions
and linked instances. Arbitrary-plane mirrors lower to native mirrors,
without substitute body rotations. Independent native tests exercise signed
and zero translation edits, rotation edits, shared identities, saved
reopening and a diagonal mirror followed by a Boolean join.

Native Remove history retains physical source names, so subsequent
physical rename allocation reserves those names independently of live
and completed body names. Removed bodies do not become live geometry.
This fixes a discovered owner-isolation regression without changing
authored names or geometric expectations.

Production SCPF comparison is pinned at
538faa7e999b5b40c111d1a7c105bbceb15c7ce5; existing fixed sketch frame
conventions are compatible. General reusable planes and arbitrary native
mirror are additive CBPF capabilities, not claimed production parity.
No SolidCraft version change. Face-derived planes and unqualified
revolve, loft and path-pattern combinations remain outside the extension.

## Qualification and exact acceptance

| Gate | Run | Result |
| --- | --- | --- |
| Focused candidate | 48096199675 | 1656 unit, 160 integration, 82 selected native and 8 owners passed |
| Focused owner/Boolean expansion | 48118039829 | 1656 unit, 160 integration, 84 selected native and 8 owners passed; backend 38.0 s |
| Full draft, initial | 48118749750 | 540 primary native passed; documentation inventory failed |
| Full draft, corrected | 48119594567 | All five layers and 8 owner modules passed; backend 117.9 s |
| Exact Ready | 48120398702 | Validated reuse of the exact full draft result |
| Governed merge | 48120705824 | Squash passed |
| Permanent | 48120777894 | All five layers and archive passed; backend 116.8 s |

Permanent: 1656 unit, 160 integration, 540 primary native and 365 tooling
passed; two existing skips. Static and API/documentation checks passed.
The permanent evidence and snapshot were produced from the merged source,
not assumed from the PR result.

Ready tested synthetic merge b16be51058ed91e32b3122fac438b17402c662b5
on I004 DEV 2d59404dd9aadac72399598fad10d478fa90ac44 and head
048eaf61c4176721111c946102f1d61a858a0343.
Accepted DEV 7c2e2c1038d682aa040f573e929debeb3b964436;
permanent evidence 8fad5215faf47b8f9dbb214ac3803cf1a3f999fb;
snapshot/step0128 18dfc7c33ce0191dc572619cb4c41fbc374efb17.
Qualified, accepted and archive tree
79bea6c55e981da50413932d0723773e8432ea30 verified from Git.
Archive parents S127 656e2b6d788ceacffbd8b204d2bbda56adc2f08e and accepted
S128 source. The S127 tag remains unchanged. Permanent artifact 16195816925;
Ready reuse receipt 16195930176. Agent publication and Pages request jobs
passed; actual Pages and extended qualification are independent.

## Iteration account

The prior implementation report recorded approximately 29 elapsed minutes,
not measured continuous labor. The final continuation began at 17:23 UTC;
governed merge occurred at 17:38:41 and the immutable archive was created
at 17:43:27. Approximately 20 elapsed minutes to archive, including
necessary qualification and acceptance dependencies, not 30 minutes of
measured productive work. Independent review of the real catalog consumer,
architecture and CI feedback proceeded during qualification; later acceptance
checks necessarily depended on the CI results. Polling occurred during these
dependency waits. No continuous active-labor timing was collected.

Avoidable failures: formatting in the preceding focused batch; owner
isolation in 48115483984 due to the reserved native Remove source name;
and a stale exact public geometry type inventory in the final documentation
gate of 48118749750 after all 540 native tests passed. The owner name fix
keeps history and live geometry separate. The documentation fix adds only
the approved ConstructionPlane type to the exact expected inventory.
No test assertions or tolerances were weakened. The late inventory failure
forced an unnecessary repeat of a full native run; proposed earlier
source-only detection to the independent test track (#374), without changing
qualification policy. Exact Ready reuse avoided another identical full
draft run; permanent qualification still ran freshly.

Independent coordination decision: the concurrently accepted I004 change
already used 0323, so only the unaccepted S128 draft was renumbered to 0324.
Verified disjoint paths and synchronized to the accepted I004 base before
qualification. Improve next step by checking current change allocation,
native history-name ownership and all source-only API inventories before
expensive native qualification.

## Execution efficiency and improvement

### Historical performance comparison (19 December 2026)

| Measurement | [S127](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0127/manifest.json) | [S128](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0128/manifest.json) |
| --- | ---: | ---: |
| Full qualification (s) | 146.2 | 184.6 |
| CAD phase (s) | 92.2 | 116.8 |
| CAD cases | 535 | 540 |
| CAD workers | 4 | 4 |
| CLI launches | 804 | 812 |
| Tooling (s) | 17.1 | 22.0 |
| Unit (s) | 6.5 | 8.3 |
| Source integration (s) | 1.8 | 2.4 |

Qualification was 38.5 s longer; CAD was 24.6 s longer. The CAD inventory changes by 5 cases and 8 launches; inspect the added geometry and replay work rather than treating case count as a cost model. The largest recorded CAD case costs were `test_native_composed_seat_on_orthogonal_arms` (18.7 s) and `test_hub75_exact_seam_loft_and_saved_edits` (11.3 s). The timings are from separate hosted executions, not a causal benchmark; counts come from the corresponding backend JUnit inventories. No additional active work or interruption duration is inferred.

**CAD workload by exact JUnit identity.** 535 common cases: 345.1 → 428.3 summed case-seconds; 5 added identities (2.2 s), 0 removed (0.0 s). Median matched-case time ratio 1.19 across 532 cases lasting at least 0.1 s in both reports. Largest added-identity module costs: `test_reusable_construction_plane_native` (3 cases, 1.2 s); `test_shared_construction_plane_probe` (2 cases, 1.0 s). These are [predecessor](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0127/tests/backend.xml) and [current](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0128/tests/backend.xml) case observations, not parallel wall time or proof that renamed cases added new coverage.

## Remaining scope

No MAIN promotion. The real MFT Rail Corner Insert has not been migrated
or STEP-qualified with S128: the catalog uses an accepted S121 pin and has
its own active delivery. Reviewed the exact model and preserved its
reference, tolerances, material and eight cumulative edit expectations.
[Catalog #176](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/176)
records the intended shared diagonal plane and native mirror migration and
the required real-model trace and STEP comparison. No catalog source,
dependency or reference change was made. This is a separate consumer
acceptance task, not evidence that the actual MFT model is already equivalent.
