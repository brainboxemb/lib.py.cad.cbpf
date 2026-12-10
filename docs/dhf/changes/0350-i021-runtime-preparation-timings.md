# Change 0350 — Measure SolidCraft runtime preparation

Issue #759, parent #374. Baseline DEV 39417edc. No modeling step.

## Problem and design impact

The two-case S134 proof (run 48280471576) took 49.8 seconds in the qualification runner, of which backend pytest took 3.5 seconds and runtime preparation took 9.3 seconds. The host tooling installation took another 10.0 seconds outside the runner. Full I017/S133 runs show preparation and CAD execution varying independently. See #759 for exact runs and stage timings.

The existing runtime preparation log does not separate image pull, image inspection and the CLI version command. Measure each completed stage using a monotonic clock in the existing runtime module. Report seconds in the existing log; do not add fields to runtime.json or the cache, introduce a timing registry, change commands, alter environment isolation or relax qualification. Cache reuse reports reuse, not zero-duration execution. Failed commands still raise and never publish successful evidence.

## Ordered work and acceptance

1. Confirm baseline and record this change before implementation.
2. Add three elapsed measurements immediately after the existing successful stages. Preserve all runtime identity and version checks and evidence bytes.
3. Prove exact timing output with a deterministic mocked clock, command arguments, unchanged evidence and no timings for reuse or failed pull. Retain the three existing cache and version tests.
4. Run cheap source and build module checks before full qualification at a compatible integration boundary. Review real logs from an actual execution before claiming measured runtime component costs or a speedup.
5. Keep I020 and S134 coordination under #374; do not edit another track's PR or an accepted snapshot. No new workflows, product behavior or qualification scope.

This is measurement, not an optimization claim. The installed-package boundary and separate module tests remain intact.
