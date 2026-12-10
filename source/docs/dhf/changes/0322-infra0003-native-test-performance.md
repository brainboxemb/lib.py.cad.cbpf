# Change 0322 — I003: integrate native test performance improvements

Status: approved scope, implementation in progress. Issue #682. Base DEV
8cae3253 (S126), after I001/I002. Frozen qualified candidate #672 at
6bbb2b7c, incorporating #651, #664 and #667. Previous candidate reports
are retained as historical engineering evidence, not current acceptance.
No functional step advancement or MAIN promotion.

## Objective

Reduce unnecessary native test execution overhead while preserving
independent geometric assertions, saved/reopened states, exact test
inventory and traceable evidence. Integrate the already qualified
candidate without expanding its scope.

## Implementation and verification sequence

1. Confirm all fourteen non-build.yml candidate predecessor blobs exactly
   match current DEV (including absent new paths). Check active S127
   overlap and coordinate integration. Preserve the frozen original PR.
2. Transfer the exact fourteen blobs from #672, excluding its temporary
   build request. Use ordinary light draft feedback. Inspect the actual
   changed fixtures, lifecycle test and optional save decisions.
3. Qualify Ready against the exact current DEV base, including all
   existing gates; compare evidence with permanent I002/S126
   run 48075817091, artifact 16175416075.
4. Review actual native process launches, saved files, command counts,
   parameter edits, reopen targets, reset phases, cleanup and evidence
   hashes. Verify no geometric assertion or test contract was removed.
   Review conditional model links and actual rendered current Pages
   output; preserve frozen history.
5. Merge via existing owner policy only after review; verify permanent
   current evidence, historical directory/tag identity, independent
   Extended and Pages, and record observed performance and any gaps.
   Close superseded candidate PRs only after accepted incorporation.

## Acceptance checkpoints

| ID | Criterion | Evidence |
| --- | --- | --- |
| Q01 | Exact approved payload, no product/API/config/step changes | Git tree and diff |
| Q02 | Original test identities and outcomes retained; one additional source lifecycle regression | JUnit comparison |
| Q03 | Existing TEST IDs and VER/case mappings retained | Verification JSON comparison |
| Q04 | Persistent roles execute isolated reset phases, terminate successfully, retain independent assertions | Native traces, role lifecycle and source regression |
| Q05 | Optional saves remove only unused files; all reopened paths still exist | Command and artifact audit |
| Q06 | Batched edits retain all required observed states and assertions | Diff and native evidence |
| Q07 | Actual launch/save/change counts and wall-clock durations reported, no unsupported causal claims | Comparable evidence, runner identity |
| Q08 | Current API and rendered Pages evidence targets resolve | Actual artifacts and publication |
| Q09 | All required gates green on exact current ready and permanent source | CI evidence |
| Q10 | No new archive, all accepted evidence directory hashes/tags preserved | Before/after Git identity |

The 120-second fresh qualification objective remains an outstanding
performance target, not a basis for dropping checks. Distinct hosted
runner environments do not prove causal speedups. No new optimization
experiments, changes to reuse policy, history renderer #679, agent reader
cleanup, product architecture, or migration of additional fixtures.
