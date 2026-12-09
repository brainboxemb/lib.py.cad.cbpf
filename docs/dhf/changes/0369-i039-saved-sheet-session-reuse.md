# Change 0369 — Complete saved-sheet native session reuse

Issue #814, approved test infrastructure program #374.
Baseline I037 accepted 6aef9ddd, Ready run 48342667911,
artifact 16304446647. Current product DEV 154e257e, S136.
I038 and product snapshot acceptance remain independent boundaries.

## Design

Apply the existing native_session build and verify roles to the six
remaining multi-phase functions in the existing sheet test module.
The tests require saved design identity and independent verification,
not a new OS process. Keep the three single-phase cases cold.

| Existing test family | Cases | Local launches |
| --- | ---: | ---: |
| Components saved edits | 2 | 4 |
| Grouped sheet bodies | 1 | 2 |
| Optional cut before fold | 2 | 4 |
| Independent switches | 2 | 4 |
| Bracket semantic edge names | 2 | 6 |
| Semantic sheet owner | 2 | 4 |

For the bracket family, the second verify context reuses the verify
role after the existing empty-document reset. Keep reopen-thicker.json,
thicker.sc and every other trace and save path unchanged. No fixture,
product, scheduler, assertion, test ID or evidence schema changes.
The isolated mode retains its cold-session behavior.

## Acceptance

1. Confirm exact source parity when only the 13 added role arguments
   are removed.
2. Select all 28 cases of the existing module via temporary build.yml
   on step0136. Compare case identities, actual ordered native requests,
   response geometry, save/reopen files and reset/exit evidence to I037.
3. Restore the inherited request; run full current Ready qualification
   after the S136 and I038 integration boundaries. Confirm the full
   inventory, overall process count and geometry results.
4. Use only the governed merge path. Never reduce qualification scope,
   modify accepted snapshots or claim a causal speedup from different
   hosted runners.

## Focused proof

Run 48346054326, source 2e7cf8ab, artifact 16304328497, passed
static and all 28 module cases on S136. Downloaded archive SHA-256
c3ba941b16f7a09710e20242d7f747bbfc6a3953e15eb0ccf737e6aebe56a84b
matches GitHub. All 28 exact node IDs and outcomes match the S133
I037 Ready artifact. The 11 newly reused cases have 24 independent
phase traces, including both thicker-model verification phases.
All 24 resets verified; 998 non-reset native requests have identical
ordered commands and arguments after case-path normalization. All
455 compared geometry/face/edge/sketch/component/timeline payloads
match at absolute tolerance 1e-8 and relative tolerance 1e-10.
All 22 saved model files retained. Runtime identity equal.

Case-local launches for the changed cases 24 to 0; the entire
focused module now has just five CLI launches (two persistent roles
and three deliberately cold cases), all exits zero with no incomplete,
preparation or cleanup errors. Focused runner 62.349 s, backend
25.533 s. The observed complete module JUnit case-duration sum
44.333 to 23.205 s is a cross-runner, full versus focused comparison,
not a controlled qualification speedup. Full Ready still pending.
