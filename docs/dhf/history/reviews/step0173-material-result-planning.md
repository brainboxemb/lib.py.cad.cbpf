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

## Evidence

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

## Execution review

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
