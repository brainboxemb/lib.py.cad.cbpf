# S174 — Shared material authoring and ownership

Date: 2026-12-15 UTC. Change 0443, PR #1089, issue #947.

## Accepted architecture

The existing authoring application commit now serves relative Move,
Boolean applications, Scale, Split and joint cut. Exclusive current-root
and metadata preflight is shared. Role activation retains its enclosing
atomic boundary. Tests prove actual shared commit invocation and rollback
after registration mutates the owner, metadata refusal outside collectors,
and feature capture rollback.

The neutral material_ownership analysis supplies exact path counts,
node identities and shared producer identities. The adapter reuses this
analysis and material_closure, retaining its separate incoming-reference
audit and actual geometry/owner validation. Owner inspection binds
role declarations into the existing serialized payload instead of
serializing the Move source again at every level.

Product changes: four Python files, +158/-229 lines (net -71). Combined
S173–S174 product diff: +257/-319 (net -62). No new persistent registry,
public API, command protocol, modeling capability or consumer migration.
Current continuation restrictions are deliberately preserved, not all
proven backend limitations. The existing software architecture
description is updated in this retrospective.

## Acceptance

| Check | Result |
| --- | --- |
| Candidate | 71670817f3ae210570dd006a7d2eb1244831e932 |
| Focused | 49540936548, passed |
| Full Ready | 49541229299, passed |
| Accepted DEV | 5209f5fbdfc65ad6082f5f5f1d3ea19b8dc7120d |
| Permanent | 49542554711, passed |
| Extended | 49544247636, passed |
| Evidence | 5154c3f6a6406f1fd1c387adc647b9e07bbc703a |
| Archive | snapshot/step0174, da2a7c9a14d58ee9b5df1c5a292f1ddbd021fa01 |

Candidate, DEV and archive tree: 3d48d9f55a654a128d70e2afbb8c7cb8ea306b49.
Ready and permanent: 2257 unit, 504 source integration, 539 tooling,
seven architecture, 886 SolidCraft (4193 total).
Archive, agent and DEV Pages request jobs succeeded.

## Review and next work

Focused 49540699348 failed the Given/When/Then test contract; fixed
without relaxing the checks. Ready backend elapsed 289.1 s, permanent
349.4 s, compared with S173 Ready 220.2 s. Ready had the same four
workers, 886 cases and 1057 CLI launches; all workers slowed by about
30–32%, and tooling also slowed (27.9 to 39.2 to 46.0 s). This is
uncontrolled CI timing, not a proven product regression or exclusion
of one. Keep the observation for a comparable measurement if needed.
Exact active work duration was not recorded.

Continue the existing P3 effect validation obligation. Review the
remaining history-specific restrictions against actual neutral
invariants and qualified backend evidence at package exit. No new
architecture program or feature-by-feature Scale extension.

## Execution efficiency and improvement

### Historical performance comparison (19 December 2026)

| Measurement | [S173](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0173/manifest.json) | [S174](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0174/manifest.json) |
| --- | ---: | ---: |
| Full qualification (s) | 298.7 | 444.9 |
| CAD phase (s) | 232.8 | 349.4 |
| CAD cases | 886 | 886 |
| CAD workers | 4 | 4 |
| CLI launches | 1057 | 1057 |
| Tooling (s) | 28.6 | 46.6 |
| Unit (s) | 9.1 | 14.4 |
| Source integration (s) | 2.9 | 4.7 |

Qualification was 146.1 s longer; CAD was 116.6 s longer. The CAD case and launch counts are unchanged; the elapsed difference is not explained by inventory growth. The largest recorded CAD case costs were `test_combined_worktop_saved_geometry` (24.1 s) and `test_native_composed_seat_on_orthogonal_arms` (20.0 s). The timings are from separate hosted executions, not a causal benchmark; counts come from the corresponding backend JUnit inventories. No additional active work or interruption duration is inferred.

**CAD workload by exact JUnit identity.** 886 common cases: 804.9 → 1205.0 summed case-seconds; 0 added identities (0.0 s), 0 removed (0.0 s). Median matched-case time ratio 1.46 across 873 cases lasting at least 0.1 s in both reports. These are [predecessor](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0173/tests/backend.xml) and [current](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0174/tests/backend.xml) case observations, not parallel wall time or proof that renamed cases added new coverage.
