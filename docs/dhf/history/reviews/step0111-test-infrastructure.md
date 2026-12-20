# Step0111 — Test infrastructure and verification improvement: completion review

Accepted 2026-12-06. [#374](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/374),
[Change 0250](../../changes/0250-s111-test-infrastructure.md),
[PR #569](https://github.com/brainboxemb/lib.py.cad.cbpf/pull/569).
Written after permanent primary, extended and exact archive verification.
UTC timestamps; elapsed wall time is not measured active engineering time.

## Delivered scope

The maintainer allocated S111 solely to test improvement. Consolidate three
reviewed input PRs without changing public modeling behavior:

| Input | Change | Delivered proof |
| --- | --- | --- |
| #564 | [0246](../../changes/0246-shell-test-measurement-reuse.md) | Reuse unchanged measured body; exactly three fewer measure calls in combined Shell test. |
| #566 | [0247](../../changes/0247-hole-native-test-ownership.md) | Two reusable Hole cases move to Forge integration owner; shared case/query fixtures, all eight saved edits and evidence retained. |
| #568 | [0249](../../changes/0249-sketch-pattern-center-proof.md) | Independent complete rectangular and circular center sets and initial mirror centers; no additional native calls. |

All 745 src/api/examples blobs equal the accepted S110 snapshot.
Pinned production Forge main 538faa7e999b5b40c111d1a7c105bbceb15c7ce5;
no public extension, compatibility break or changed production-parity gap.
Existing primary gates and runtime unchanged. No new test cases or removed
assertions. No main promotion. T07 enforcement and the rest of T09/T10
remain open; the Box writing pilot remains independently owned.

## Qualification and evidence

| Run | Scope | Observed wall s | Manifest / backend s | Result |
| --- | --- | ---: | --- | --- |
| 47679047118 | S111 draft focused | 99 | source only | Passed |
| 47679235100 | S111 full candidate | 325 | 285.480 / 160.728 | Passed |
| 47679989984 | S111 permanent | 406 | 260.044 / 129.738 | Passed, archive and dispatch |
| 47680573009 | Independent extended | 131 | 67.6 / 38.8 | 3 passed |

Retained S110 artifact 15996419462 compared with candidate 15999663282 and
permanent 16000458935 (ZIP CRC checked). Normalize only the declared Hole
path move and the active API test's step parameter.

| Measurement | S110 | S111 |
| --- | ---: | ---: |
| Unit passed | 1501 | 1501 |
| Source integration passed | 73 | 73 |
| Primary native passed | 487 | 487 |
| Tooling passed / pre-existing skipped | 378 / 10 | 382 / 10 |
| Static architecture | 5 | 5 |
| Docs / active API | 1 / 1 | 1 / 1 |
| Expanded TEST/VER/case/status relations | 567 | 567 |
| Evidence link tuples | 239 | 239 |
| Documented review function records | 351 | 353 |
| Legacy-pending function records | 565 | 563 |
| Native CLI launches | 750 | 750 |

All old JUnit identities and outcomes match after the two declared
normalizations. The four additional tooling cases originate from already
accepted API navigation PRs #560/#565, not S111 test code. All expanded
semantic and evidence link tuples match. Combined Shell session/reopen
measure requests 2+4 -> 1+2; all remaining tool-command sequences match,
as do standalone Shell, both Hole cases and the four saved Sketch Pattern
examples. Before/after center dictionaries match. No native launch removed.
The observed S111 candidate and permanent runner times exceed S110
(223.113 / 122.475 seconds). Do not claim a controlled speedup: runners
vary and the actual improvement is three redundant RPCs removed.

## Exact acceptance and chronology

- 17:23:16 maintainer allocates S111; change-first consolidation.
- 17:25:35 draft #569 opens; 17:27:17 focused pass, 17:27:32 ready.
- 17:32:59 combined full pass; evidence review in subsequent requested
  session at 17:32:47, local comparison and freshness verification.
- 17:34:36 owner-policy merge requested; accepted source
  75fdccac00035dc041c6128b2e07b7be7781937a. Candidate head
  18144d6a715d3f0e8a48a60da2f425ee2b4c02f4; tested merge
  de8ece5af4d519def7e6dfcb623acd6bedfc92c8. Identical source tree
  4002b42a41cdca5747ecd8b88300beeb9ae7fb80.
- 17:35:05 permanent qualification starts; 17:40:50 primary and evidence
  publication succeed. Evidence build commit e24c7bbfc0c075333d9bcb7d5cc1acb7ace7f8c5.
- 17:41:11 archive success: [snapshot/step0111](https://github.com/brainboxemb/lib.py.cad.cbpf/tree/snapshot/step0111)
  575ea086aba4c412cec3821cdd719197708d6bd9, exact accepted source tree,
  parents prior immutable S110 d17d63ae42947a008421ad4675164cb48761a9f5
  and accepted S111 source. S110 tag unchanged.
- 17:41:43 agent projection succeeds; 17:41:50 Pages dispatch succeeds
  (actual deployment not independently inspected).
- 17:42:58 independent Extended passes all three selected cases.
  Runtime: cad-solidcraft v0.3.11, SolidCraft CLI 0.54.1; exact image
  digest sha256:558ed1e01eee94607f0eb568dc2e37c77c1c66c4385a3f90a8d5cdb551ab5039.
- Input PRs #564/#566/#568 closed as superseded after archive verified.

## Execution efficiency and improvement

### Historical performance comparison (19 December 2026)

| Measurement | [S110](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0110/manifest.json) | [S111](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0111/manifest.json) |
| --- | ---: | ---: |
| Full qualification (s) | 223.1 | 260.0 |
| CAD phase (s) | 122.5 | 129.7 |
| CAD cases | 487 | 487 |
| CAD workers | 3 | 3 |
| CLI launches | 750 | 750 |
| Tooling (s) | 44.3 | 64.3 |
| Unit (s) | 7.3 | 7.8 |
| Source integration (s) | 1.8 | 1.9 |

Qualification was 36.9 s longer; CAD was 7.3 s longer. The CAD case and launch counts are unchanged; the elapsed difference is not explained by inventory growth. The largest recorded CAD case costs were `test_composed_cut_pattern_saved_edits` (22.3 s) and `test_native_composed_seat_on_orthogonal_arms` (17.7 s). The timings are from separate hosted executions, not a causal benchmark; counts come from the corresponding backend JUnit inventories. No additional active work or interruption duration is inferred.

**CAD workload by exact JUnit identity.** 485 common cases: 331.1 → 352.3 summed case-seconds; 2 added identities (18.0 s), 2 removed (17.6 s). Median matched-case time ratio 1.06 across 479 cases lasting at least 0.1 s in both reports. Largest added-identity module costs: `test_hole_composition_native` (2 cases, 18.0 s). These are [predecessor](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0110/tests/backend.xml) and [current](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0111/tests/backend.xml) case observations, not parallel wall time or proof that renamed cases added new coverage.

Approval to archive elapsed 17m55s across two requested sessions,
not uninterrupted active work. No failure in the combined S111 focused
or full gate. The earlier input PRs required a Ruff-only repair and a
change-number collision repair; three independent full runs plus the
combined and permanent runs cost more than a single batched candidate.
The three changes were separately qualified before S111 allocation.
For later compatible test slices, batch independent changes before
one full run while retaining separate change records and reviewable
commits. A concurrent Box change-number collision was communicated,
not silently edited.

While permanent CI ran, the test track replayed existing S111 native
observations for the next Hole/profile quality slice; no new runtime
calls needed. That separate candidate and a Sketch Pattern ownership
move are not S111 acceptance evidence. The test track does not reserve
the next step; modeling ownership resumes. No new enforcement or
relaxation of existing qualification gates.
