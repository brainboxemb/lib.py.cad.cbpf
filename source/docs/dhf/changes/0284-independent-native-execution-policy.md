# Change 0284 — Restore fast draft feedback and independent native scheduling

Refs #622 and #374. Maintainer approved the CI simplification plan on
2026-12-07. Baseline accepted S118 ef237a47; no modeling step or archive
modification. This is the first bounded slice, not a second CI system.

## Design

Reuse automatic draft selection, the existing independent module checks
and native_parallel. Ordinary drafts without a branch-owned build request
run static/unit/source docs only. Modern automatic source-only feedback
uses the already prepared tooling interpreter and the active product
source path, without reinstalling tools or building a second environment.
This is exploratory, not a package-install or native qualification.
Explicit local selections, integration, and native runs retain isolation.
Full aggregate tooling tests remain mandatory for full acceptance.
Automatic draft source-only and targeted feedback omit the aggregate
suite; the existing affected-owner module workflow remains independent
until its later consolidation. Preserve all original assertions and
source contract checks.

Full primary native batch execution without requested model collections
uses the existing scheduler independently of strategy and draft state.
Fail-fast signals peers at case boundaries and allows fixture cleanup.
Continue-on-error drains all workers. Incomplete/failed shards cannot
publish combined successful evidence. Report worker count, strategy and
reason; preserve explicit single-worker, targeted, isolated, historical
and extended execution constraints. No new scheduler or merge policy.

## Ordered acceptance

1. Reconcile against S118; keep full primary and extended contracts intact.
2. Test source selection, check plans, worker strategy, stop/teardown,
   missing/duplicate outcomes, and actual draft feedback.
3. Demonstrate explicit full primary and ready qualification with identical
   product inventory/runtime and accepted evidence. Compare observed
   durations, not fixed speedup promises.
4. Integrate only through the existing governed issue PR. Keep immutable
   S118 evidence untouched; coordinate the next modeling boundary.
5. Subsequent CI/Pages/history consolidation is separately staged; do not
   delete existing entrypoints before replacement and recovery are proven.

## Observed S118 development evidence

Automatic draft run 47846188540: 29.6 s runner, 1544 passing unit cases, no
native runtime or second installation. Explicit full fail-fast draft run
47846588072: three workers, identical native inventory and all passing;
native stage 100.0 s, total runner 205.0 s. Both are exploratory. S119
base 180869b7 supersedes S118; the temporary full draft request is removed
and the exact S119 base build.yml is retained. Fresh acceptance required.
