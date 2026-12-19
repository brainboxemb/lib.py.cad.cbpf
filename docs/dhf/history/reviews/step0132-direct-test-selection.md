# S132 — Direct test selection

## Outcome

Accepted on DEV in #737, resolving #734 and the active registry scope of #201. Change 0342 replaces the active model group registry with direct paths relative to `tests/`, following the SCPF direct-selection approach. The old registry contained 47 groups, 144 memberships and 114 unique modules; its 194 content lines were removed. Historical readers and accepted snapshots remain supported. No new runner, registry or workflow was introduced.

An explicit `library_tests` list selects primary backend cases in files or directories; `all` or omission retains the complete selected layers. Source-only layers are not narrowed by that list. Directory/file overlaps are deduplicated and invalid, empty, outside-scope and non-test requests fail explicitly. No implicit smoke tests are added to an exploratory direct request. Full Ready and permanent qualification retain the complete primary inventory, independent of the draft request. Existing evidence field names remain compatible with historical consumers.

## Qualification

| Check | Result |
| --- | ---: |
| Unit | 1668 passed |
| Integration | 164 passed |
| SolidCraft | 544 passed |
| Tooling | 438 passed, 2 existing skips |
| Static architecture | 6 passed |
| API and documentation contracts | Passed |

All eight infrastructure modules passed on the reconciled implementation draft 48263533883. Full Ready 48263932921 passed (124.0 s backend, 202.4 s runner). Permanent 48264754441 passed (97.5 s backend, 156.2 s runner), including publication, archive and agent publication. Extended qualification 48265381451 completed successfully.

Accepted source: `9bb23bdba99ffe8b459ea0006028aadfc33be7f1`. Tested merge and accepted snapshot share exact tree `d6f41f2556b33492e23dcd4b34124c569b292d13`. Immutable snapshot: `b4814567113f25744cf1a3805caabdbfdccaed60` (snapshot/step0132). Published evidence: `436ab865360ac83643dd260ae415f01f9f75cf04`, `step0132/`.

Compared permanent JUnit identities and outcomes with accepted I014 evidence at `7df8ae92cafaf1d11aff937b3cd191b8e085b19d`, normalizing only the active-step label in test names. All unit, integration, backend, static and documentation identities/outcomes are unchanged. Tooling adds 32 cases, with none removed and the two existing skips retained. Full model-selection JSON is identical: 561 collected, 544 selected, 17 omitted, 14 retired. The 355 logical TEST records and 255 diagnostic records are identical apart from regenerated artifact hashes. Product source, product tests, qualification inventory, runtime pin and functional specifications were unchanged by S132.

## Measured focused execution

| Metric | S131 (48251969276) | S132 (48263533883) |
| --- | ---: | ---: |
| Requested cases | 14 | 14 |
| Additional implicit cases | 79 | 0 |
| SolidCraft elapsed | 43.1 s | 8.8 s |
| Runner elapsed | 108.2 s | 69.1 s |

The requested 14 case identities were verified against the earlier run. Both focused runs used one worker and the same runtime configuration. The backend elapsed reduction was 79.6%; total runner reduction was 36.1%. These are individual observed runs, not a statistically controlled general speedup. Full qualification remains mandatory.

## Iteration retrospective

The first source qualification failed formatting in three files; the exact formatter output was applied and the repeat passed. A first direct SolidCraft run (48262620809, three cases, 5.1 s backend) demonstrated direct execution but used the wrong witness files for the comparison. The intended comparison was corrected after reconciling I014; all fourteen I014 scope regression cases were retained. No full backend run was requested before the corrected focused result passed. The full Ready and permanent executions remain separate under the current milestone policy; #623 tracks that potential duplication.

### Closeout incident — agent compliance and avoidable qualification cost

The agent created `review/step0132-direct-test-selection` for #738,
contrary to the existing AGENTS.md instruction to use issue branches
and the owner-authorized merge policy. This was an avoidable agent
process error, not a defect in the allowed branch roles. The merge
policy correctly refused the branch, but only after qualification.
The agent must validate branch naming before creating a branch or PR.

The exact tested merge `cab15b7e` differed from current DEV
`acd3d10e` in only two Markdown files. Nevertheless, run
[48267790481](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48267790481)
(job 148177534142) classified the change as requiring software
qualification. Its measured cost was:

| Avoidable work | Observed |
| --- | ---: |
| Qualification runner | 195.6 s |
| SolidCraft phase (included in runner) | 120.7 s |
| SolidCraft session wall time | 120.5 s |
| Batch containers | 4 |
| Observed CLI launches (not test cases) | 819 |
| Additional infrastructure module jobs | 8 |
| Replacement PR | 1 |

The times overlap and must not be added. Module execution and agent
coordination add further overhead not included in the runner duration;
total resource cost and productive/idle time were not measured.
The specific reason for the classifier's conservative fallback has
not been proved from the available evidence. It is separate from the
confirmed branch-naming error.

The agent recreated the same Markdown-only tree on a valid issue
branch in #743. Run 48268648359 skipped software qualification and
the module matrix; the governed merge succeeded at `8f691d1b`.
Issue #734 was closed at 09:15:11 UTC (10:15:11 CET).
No accepted software, qualification evidence or snapshot was changed.

Maintainer correction: #745 requires the existing branch-role check
(`merge_method`) to run before PR software qualification and module
selection, without changing allowed roles, adding a second allowlist
or weakening merge gates. This is a supplementary safeguard, not a
substitute for the agent following AGENTS.md. Keep the incident cost
in S132's retrospective, separate from S133's feature development.
The corrective CI change is not yet implemented or qualified.

Design decisions: the direct list narrows only the backend layer, not unit/integration/static/docs; implicit smoke additions are removed only from exploratory requests. The historical field names are deliberately retained to avoid changing downstream evidence contracts.

Further work: #562 Hole and Shell specification quality; #623 qualification reuse; #745 early branch-role validation. Infrastructure ownership remains a separate workstream.

## Execution efficiency and improvement

### Historical performance comparison (19 December 2026)

| Measurement | [S131](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0131/manifest.json) | [S132](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0132/manifest.json) |
| --- | ---: | ---: |
| Full qualification (s) | 188.8 | 156.2 |
| CAD phase (s) | 116.9 | 97.5 |
| CAD cases | 544 | 544 |
| CAD workers | 4 | 4 |
| CLI launches | 819 | 819 |
| Tooling (s) | 24.7 | 21.8 |
| Unit (s) | 9.0 | 7.0 |
| Source integration (s) | 2.4 | 1.9 |

Qualification was 32.6 s shorter; CAD was 19.5 s shorter. The CAD case and launch counts are unchanged; the elapsed difference is not explained by inventory growth. The largest recorded CAD case costs were `test_native_composed_seat_on_orthogonal_arms` (17.9 s) and `test_hub75_exact_seam_loft_and_saved_edits` (9.3 s). The timings are from separate hosted executions, not a causal benchmark; counts come from the corresponding backend JUnit inventories. No additional active work or interruption duration is inferred.

**CAD workload by exact JUnit identity.** 544 common cases: 428.9 → 358.6 summed case-seconds; 0 added identities (0.0 s), 0 removed (0.0 s). Median matched-case time ratio 0.81 across 531 cases lasting at least 0.1 s in both reports. These are [predecessor](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0131/tests/backend.xml) and [current](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0132/tests/backend.xml) case observations, not parallel wall time or proof that renamed cases added new coverage.
