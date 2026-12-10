# Change 0398 — Pages responsibility and dependency cleanup

Issue #910. Maintainer direction 2026-12-10: inventory the mixed Pages
module and organize it by responsibility. Baseline DEV `7b1ae1c4`.
This is an infrastructure cleanup, not a new modeling milestone.
Promotion #909 is already open; do not merge this independent change
into its release candidate without a separate scope decision.

## Observed design impact

The [module inventory](../../../modules/pages/README.md) records all
35 source files, actual workflow interfaces and read/write boundaries.
`SiteGenerator` imports the archive-index lookup from the checkout
preparation command. The archive module already owns the same current
and legacy index paths. This is an avoidable dependency from content
generation into orchestration.

## First implementation slice

1. Record the inventory and proposed dependency direction in the owning
   module, leaving the global architecture and site operating instructions
   authoritative in their existing locations.
2. Transfer the existing pure archive-index lookup to the archive
   module, reusing its path constants. Both Pages callers use that
   owner directly. Preserve the existing optional lookup and rejection
   of mixed registers. Keep `verify_legacy`'s mandatory-index validation
   and error behavior unchanged.
3. Move the existing focused mixed-index assertion to archive tests;
   retain every existing checkout/generation test. Exercise each
   supported index path, absent and mixed input in the owner test.
4. Qualify affected archive/Pages modules and the current exact-head
   candidate, including rendered compatibility and trusted publisher
   checks as applicable. Preserve S137 and all accepted snapshots.
5. Review the wider boundary proposal before moving workflow
   entrypoints, publication code or generic CI ownership. Keep the
   independent release promotion and concurrent #774/#908 changes
   outside this scope.

No new package, dependency, workflow, runtime, public CAD behavior,
data schema, page route or historical publication rule. No ref
publication in a read-only job; no candidate execution in a write job.
No change to the required qualification gates.

## Second bounded implementation slice

The trusted static publisher imports the complete document composer
solely for its list of input refs. The same source refs are independently
declared in checkout preparation. Place the existing shared lane names,
source/document ref inventories and pure input identity checks in
`lane_identity.py`. Composition, publication and checkout preparation
consume this shared vocabulary directly. Preserve ref order, optional
stable build identities, required TEST evidence, all rejection messages
and the existing per-lane freshness checks. The Git ref write functions
remain unchanged. Add explicit unit cases and retain every existing
publisher/checkout test. No new dependency or workflow path.
