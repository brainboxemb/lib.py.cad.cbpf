# S173 — Material result planning consolidation

Date: 2026-12-15 UTC. Change 0442, PR #1087, issue #947.

## Accepted scope and architecture

Existing material ResultKey is now the planned receiver identity.
Ordinary and role-selected relative Move use the same plan_transform
lowering. The separate target_role field and _realize_split_side path
are removed. The execution ledger resolves exact material keys directly.
Command-index projections remain explicit for metadata and history.
Existing role accounting, backend capability boundaries, managed Move
effects, parameter semantics, neutral inspection encoding and public
behavior are preserved. No new CAD operation, production Forge change,
runtime change or consumer migration.

Product diff: five Python files, +99/-90 lines. The net nine additional
lines make material identity versus command-index boundaries explicit;
one duplicate operation path is gone. The unit test observes the actual
shared lowering and compares ordinary and role-selected symbolic and
literal payloads. Remaining P3 obligations concern authoring transactions,
neutral material graph accounting, inspection serialization and shared
effect validation. Backend incoming-reference checks and observed
ownership remain adapter responsibilities.

## Verification and release evidence

| Check | Result |
| --- | --- |
| Candidate | f68b249d05b8a786b8512a7eb2c89e6c9de9f705 |
| Focused | 49535004199, passed |
| Full Ready | 49535323427, passed |
| Accepted DEV | 6cb020a74443d4961ee2788d7bcc7916fcc62c1b |
| Permanent | 49536349318, passed |
| Extended | 49537518086, passed |
| Evidence | 5a4b0f293c7d7b2cae24fc01b8772cb6474a5101 |
| Archive | snapshot/step0173, d48c66910f0d6a8938fa83c8981e0be6076becf8 |

Ready and permanent: 2245 unit, 504 source integration, 539 tooling,
7 architecture, 886 SolidCraft (4181 total). Candidate, merged revision
and archive all have tree cab2235021861a70c26bf55ee9c964095822755c.
Archive and agent publication succeeded.

## Execution efficiency and improvement

### Historical performance comparison (19 December 2026)

| Measurement | [S172](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0172/manifest.json) | [S173](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0173/manifest.json) |
| --- | ---: | ---: |
| Full qualification (s) | 299.1 | 298.7 |
| CAD phase (s) | 234.2 | 232.8 |
| CAD cases | 886 | 886 |
| CAD workers | 4 | 4 |
| CLI launches | 1057 | 1057 |
| Tooling (s) | 28.4 | 28.6 |
| Unit (s) | 9.0 | 9.1 |
| Source integration (s) | 3.0 | 2.9 |

Qualification was 0.4 s shorter; CAD was 1.5 s shorter. The CAD case and launch counts are unchanged; the elapsed difference is not explained by inventory growth. The largest recorded CAD case costs were `test_combined_worktop_saved_geometry` (15.4 s) and `test_native_composed_seat_on_orthogonal_arms` (12.5 s). The timings are from separate hosted executions, not a causal benchmark; counts come from the corresponding backend JUnit inventories. No additional active work or interruption duration is inferred.

**CAD workload by exact JUnit identity.** 886 common cases: 808.7 → 804.9 summed case-seconds; 0 added identities (0.0 s), 0 removed (0.0 s). Median matched-case time ratio 1.00 across 871 cases lasting at least 0.1 s in both reports. These are [predecessor](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0172/tests/backend.xml) and [current](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0173/tests/backend.xml) case observations, not parallel wall time or proof that renamed cases added new coverage.

Focused 49534525598 failed formatting; 49534801266 failed type narrowing
between ResultKey and int. Both corrected without weakening checks.
Ready ran from 12:01:58 to qualification summary 12:06:59 UTC;
measured backend 220.2 s. Permanent qualification summary at 12:13:22,
backend 232.8 s, archive tag published 12:14:55. Exact active work duration
was not recorded; do not infer it from elapsed CI time. While CI ran,
reviewed shared authoring commit, graph traversal and material transition
owners; recorded concrete proposals in #947. No dependent candidate was
started before permanent acceptance. The choice to preserve int-only
feature metadata and existing backend guards was intentional to avoid
changing semantics during this migration. Next: consolidate existing
authoring and neutral accounting, not extend Scale or Split.
