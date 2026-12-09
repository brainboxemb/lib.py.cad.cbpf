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

All eight infrastructure modules passed on the reconciled implementation draft 48263533883. Full Ready 48263932921 passed (124.0 s backend, 202.4 s runner). Permanent 48264754441 passed (97.5 s backend, 156.2 s runner), including publication, archive and agent publication. Extended qualification is independently dispatched in 48265381451; its final outcome was not yet observed when preparing this review.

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

Design decisions: the direct list narrows only the backend layer, not unit/integration/static/docs; implicit smoke additions are removed only from exploratory requests. The historical field names are deliberately retained to avoid changing downstream evidence contracts.

Further work: #562 Hole and Shell specification quality; #623 qualification reuse. I015 remains a separate infrastructure workstream.
