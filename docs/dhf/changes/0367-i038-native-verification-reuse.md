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
