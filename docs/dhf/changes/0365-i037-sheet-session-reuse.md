# Change 0365 — Saved-sheet session reuse

Issue #804; approved test infrastructure program #374; diagnostic #801.
Source baseline DEV c0216811 (step0133). I033 Ready execution
0a02a2cf, run 48336962222, is the source-equivalent comparison
for the existing 544 primary cases. The earlier I032 runtime report
and the inspected current report each record 819 process launches.

## Design

Reuse the existing independent build/verify roles of native_session
for the six saved-sheet cases below. The test contracts require
persistent geometry and independent saved-model verification, not
a fresh operating-system process. The existing fixture resets each
role and checks empty geometry, parameters, timeline and component
state. Isolated mode remains cold. The other cases retain their
existing lifecycle choice.

| Existing test | Cases | Existing launches |
| --- | ---: | ---: |
| sheet cut pattern then fold, count/pitch edits | 1 | 2 |
| sheet counterbore and formed cuts, root/component | 2 | 4 |
| contour ordinary hole, root/component | 2 | 4 |
| independent sheet sketch patterns | 1 | 2 |

The six workspaces in the inspected report account for 13.614 s of
summed process lifetime. This includes model work, not only startup;
it is not a forecast of savings. No fixture, product, scheduler,
test assertion, marker, inventory or evidence-path changes.

## Ordered acceptance

1. Set the two role keywords in each of the four existing tests only.
   Compare the resulting source to the baseline with those keywords
   removed; all existing behavior checks must remain identical.
2. Select the whole 28-case module with the existing temporary build
   request. Check static and SolidCraft execution, actual node IDs,
   saved files, both phase traces and process/teardown records. Leave
   restart-specific or unreviewed obligations unchanged.
3. Remove the branch-local request before Ready and run full current
   acceptance; preserve the complete selected inventory and geometry
   assertions. Report per-worker and total elapsed times, separating
   process counts from noisy runner timing.
4. Use the existing owner merge policy only after the current-head
   evidence and independent integration boundary are confirmed.
   Do not advance active_step or alter an accepted snapshot.

If a selected case fails with reuse, diagnose and retain cold execution
unless the existing reset contract is proven adequate. Do not weaken
the test to obtain a pass.
