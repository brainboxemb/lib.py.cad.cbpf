# Change 0367 — Reuse native verification roles with Forge lifecycle intact

Issue #810; approved program #374; diagnostic #801 and I037 #804.
Baseline DEV 4e0c50f5, I034 Ready run 48341093428 / 16304825323.
I037 remains a separate acceptance boundary.

## Design

Reuse only the already implemented trusted native_session roles.
The two raw shared-plane tests verify saved geometry, not an OS
process restart. Both build and verify phases can use independent
roles. The other ten cases construct and close through the actual
public Forge chain; retain those phases unchanged and reuse only
the existing raw native verification phase after reopening.

| Module | Cases | Role definitions changed | Expected local launches removed |
| --- | ---: | ---: | ---: |
| Shared construction planes | 2 | 4 | 4 |
| Composed cut pattern | 1 | 1 | 1 |
| Plastic features | 6 | 2 | 6 |
| Shell face references | 3 | 2 | 3 |

No new fixture, manager, runtime or backend changes. Keep configuration,
drawing, material, notification, migration, error/invalidation and
explicit fresh-process witnesses unchanged. No modified assertions,
test IDs, inputs, paths or saves. The shared roles may require their
own first launch on a worker; distinguish local launches from total.

## Acceptance

1. Compare code with baseline after removing only added role arguments.
2. Select all four complete modules via a temporary existing build.yml
   request. Compare 12 exact node identities, preserved model files,
   request/reply order and arguments, geometry payloads, clean reset
   and actual process records to same-runtime I034 baseline.
3. Restore the inherited build request. Review full current Ready
   acceptance, including I037's permanent boundary. Do not equate
   cross-runner timings with a causal benchmark.
4. Use only the governed merge path. No active_step, accepted snapshot,
   inventory, workflow or public lifecycle change.


## Focused proof

Run 48343493242, source 52346e59, artifact 16304437074, passed
static and all 12 selected cases. Both baseline and candidate ZIP
hashes verified; exact node IDs and outcomes match. All 24 phase
traces checked: 14 successful empty-document resets and ten unchanged
cold Forge builds. All 377 non-reset commands and arguments match
after workspace-path normalization. All 168 geometry, face/edge,
sketch, pick, timeline and component payloads match at absolute
tolerance 1e-8 and relative tolerance 1e-10. All 24 model files remain.

Case-local launches 24 to 10, plus the two shared role launches
in the focused worker. All 12 actual exits zero, no preparation
or cleanup errors; runtime identity equal. Observed JUnit sum
28.194 to 23.249 s across different runners, not a causal wall-time
benchmark. Focused runner 65.635 s, backend 26.055 s. Inherited
build request restored at 09d3f2ba. I037 merged at 6aef9ddd;
base refreshed, full Ready evidence still required after its
permanent qualification boundary.

## S136 integration boundary

Ready run 48344872862 passed on 9f337ce9 against 6aef9ddd (S133).
S136 #808 advanced DEV to 154e257e while that run was active.
Refresh the base and qualify the new active step0136. Do not merge
using the previous S133 evidence. The I037 permanent primary and
Extended both passed, but its agent publication correctly refused
an obsolete source after DEV advanced; do not retry an obsolete
publication. Wait for S136 permanent qualification and archive
before any new integration.
