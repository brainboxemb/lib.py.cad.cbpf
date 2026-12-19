# S177 — Shared operation and result contracts

2026-12-15 UTC. Change 0446, PR #1099, audit #1098 R1/R2.
Replacement architecture step; the former distance-mode draft #1097
remains parked. No new public modeling operation, IR encoding, command
schema, geometry capability or runtime revision.

## Architecture result and compatibility

**R1 closed for the existing supported scope.** Four caller/owner
permission flags and the duplicate planner continuation whitelists are
replaced by RestrictedMaterial.accepts(MaterialUse). Lineage and the
existing Move, Rotate and Scale command types declare their use.
The Scale and Split history queries delegate to restricted_origin,
retaining exact partition identity. Frontend immediate diagnostics,
neutral owner-path/exclusivity validation and backend command metadata
checks remain distinct invariants. Unsupported continuations are still
refused. The shared policy substitution tests exercise all three
validation boundaries; the independent accepted/refused matrix covers
root and component material ownership.

**R2 closed for existing exact material operand binding.** Planned
target, tool and fixed participants all use ResultKey; BodyExecution
resolves exact roles and rejects stale or aggregate scalar references.
One planned binding route uses the actual execution ledger, with the
legacy list inspection helper refusing role keys. Shared overlap logic
preserves disjoint sibling roles and separates producer metadata from
material identity. The existing fixed-participant and complete-set
demands remain distinct. Independent ledger/plan tests exercise both
role-valued operand positions without qualifying new public compositions.

Remaining explicit bounds: SolidCraft planner still refuses the
unqualified role-valued tool/fixed participant combinations. The neutral
serializer retains the existing SplitSide/Move encoding, not an
independent material binding resolver; extension requires a separately
qualified role producer/continuation. Other presentation and actual
geometry eligibility constraints remain unchanged. These are not claims
of arbitrary role composition support. The audit's R3–R5 are still open;
do not generalize the present closure to all planner/reference rules.

Actual product diff: 12 Python files, +274/-137 (net 137).
The executor no longer owns separate binding branches; the new shared
rules are explicit rather than optimized for total line count.

## Verification and release evidence

| Check | Result |
| --- | --- |
| Candidate | 8674524896b4ee3d617a5e787b9c904c8d84f1b9 |
| Focused | 49583409962, passed; 47 selected SolidCraft cases |
| Full Ready | 49583960982, passed |
| Tested merge | 94b2bfc52e0bb68b88e6ca9abdedf7855478e6c7 |
| Merged DEV | b60fcbd565082b2517f9cd24e05136a0691533b5 |
| Permanent | 49589846781, qualification and archive jobs passed |
| Evidence | 3b822b5eca9774f10e50dc64e14a1e47c18f10cc |
| Archive | snapshot/step0177, d6454bbe3e3f4a9acbcd945f033995de0fdc5ea6 |

Full Ready and permanent: 2340 unit, 504 source integration, 539
tooling, seven architecture and 894 measured SolidCraft cases, total
4284. The archive comparison against accepted source has zero
changed files. All required acceptance checks passed. Initial
candidate retries corrected formatter/lint and test description
issues; existing assertions and qualification were preserved.
No measured performance claim or full elapsed active duration recorded.
The accepted snapshot is immutable.

## Execution efficiency and improvement

### Historical performance comparison (19 December 2026)

| Measurement | [S176](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0176/manifest.json) | [S177](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0177/manifest.json) |
| --- | ---: | ---: |
| Full qualification (s) | 307.8 | 316.6 |
| CAD phase (s) | 242.3 | 247.8 |
| CAD cases | 894 | 894 |
| CAD workers | 4 | 4 |
| CLI launches | 1057 | 1057 |
| Tooling (s) | 28.6 | 30.1 |
| Unit (s) | 9.0 | 9.7 |
| Source integration (s) | 2.9 | 3.1 |

Qualification was 8.8 s longer; CAD was 5.4 s longer. The CAD case and launch counts are unchanged; the elapsed difference is not explained by inventory growth. The largest recorded CAD case costs were `test_combined_worktop_saved_geometry` (15.9 s) and `test_native_composed_seat_on_orthogonal_arms` (12.6 s). The timings are from separate hosted executions, not a causal benchmark; counts come from the corresponding backend JUnit inventories. No additional active work or interruption duration is inferred.

**CAD workload by exact JUnit identity.** 894 common cases: 798.3 → 818.7 summed case-seconds; 0 added identities (0.0 s), 0 removed (0.0 s). Median matched-case time ratio 1.03 across 871 cases lasting at least 0.1 s in both reports. These are [predecessor](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0176/tests/backend.xml) and [current](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0177/tests/backend.xml) case observations, not parallel wall time or proof that renamed cases added new coverage.

## Next step

R3 is approved for S178: share existing Component/Occurrence placement
implementation while preserving concrete definitions, occurrence identity,
API signatures and qualified behavior. The maintainer clarified that
independent branch implementation may start after the previous step is
merged while permanent qualification/archive run; reconcile the exact
accepted DEV base before Ready and never race acceptance/publication.
S178 draft #1100 is independent of the material-result correction.
R4/R5 remain open; optional feature expansion is parked.
