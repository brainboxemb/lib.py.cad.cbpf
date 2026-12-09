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


## Focused proof

Run 48339531410, artifact 16301048904, passed static and all 28
selected module cases. Compare with full I033 Ready artifact
16301751527: both downloaded archives matched their recorded SHA-256,
and the exact 28 node identities and passing outcomes match. The
six changed workspaces contain zero case-local CLI launches rather
than 12; the two existing role processes are retained. The complete
focused run recorded 29 completed launches, all zero exit codes, no
incomplete process or cleanup errors.

All twelve phase traces contain a successful seven-command reset,
including empty geometry, parameters, sketch/timeline and component
checks. Request/response IDs match; all 237 non-reset tool calls
retain their original arguments and sequence after workspace path
normalization. All 74 compared measurement/flat-pattern/sheet-body
payloads match at absolute tolerance 1e-8 and relative tolerance
1e-10. All twelve saved model files remain. The six cases' summed
JUnit durations were 14.951 s before and 9.354 s after; the complete
module was 45.215 s before and 32.246 s after. This is a different
runner and full-parallel versus focused-single-worker comparison,
not a causal wall-clock benchmark. Focused runner duration 82.780 s;
backend 35.211 s. The temporary build request was restored exactly
in bdce278b; source-only draft 48340724357 passed. Full Ready evidence
is still required.

The broader 232 double-launch saved-model workspaces are distributed
63/51/61/57 across the four baseline workers. Applying the I036
box-cycle median difference (160.18 ms) mechanically would correspond
to 10.09/8.17/9.77/9.13 s of each worker's elapsed time. This is only
a scale illustration, not a forecast or an eligibility decision:
public Forge lifecycle, runtime migration and explicit cold-start
contracts need separate review. Reuse alone has not demonstrated the
120-second full qualification target.

I034 was merged by policy at 4e0c50f5. The I037 acceptance base is
refreshed to that DEV revision; the focused evidence above remains
explicitly associated with its earlier source, not a reuse claim.
