# I036 — Same-runner SolidCraft lifecycle diagnostic

Research only, issue #801; baseline DEV 802ba1f1, active step0133.
The draft is not eligible for integration. It temporarily selects a single
existing backend test file plus one diagnostic case. No production source,
API, qualification policy, accepted test scope or snapshots change on DEV.

The published I032 runtime report contains 819 process launches, four
containers and six persistent role processes. Total process lifetime
includes idle and overlapping time, so it cannot be interpreted as CPU
time. The current report does not isolate protocol negotiation, reset,
model operations or teardown.

## Work and evidence

1. Reuse the existing native_case, native_session and native_query fixtures.
   Keep the separate build and verification roles. No new runtime manager.
2. On the same runner, warm up both modes once, then perform twelve
   cold/warm pairs with alternating order. Keep the same parameterized box,
   measurement, save, reopen, parameter edit and restoration in every pair.
3. Record monotonic times per phase and raw traces, with the run's actual
   source and runtime identity retained by the existing qualification.
   Context entry includes protocol startup for cold or the complete reset
   for warm. Context exit includes trace writing and, for cold, shutdown.
4. Require the exact geometry and successful edits in every sample. Do not
   assert performance thresholds. Compare medians and raw sample spread;
   do not extrapolate a small box to the full qualification.
5. Keep the temporary branch and its evidence for review. Do not merge the
   probe or its branch-local build request. A permanent fixture migration
   is a separate change with proof of independent saved-model obligations.

No change to the functional step or history. This does not authorize
removal of process isolation where the test contract requires it.
