# Change 0313 — Persistent native fixture pilot (#622)

Status: candidate only; base `ee8d9ee91982eb3acf4ad39b28ce32d75864ad40`. Refs #374, #622, #663,
catalog CAD #337/#338 and #387/#390. No modeling step.

The disposable #663 A/B/B/A measurement, artifact 16152495448, proved
0.455430 vs 0.143633 seconds for eight simple models (3.17x); seven reset
observations per persistent phase averaged 4.323 ms. Real process launches
8 to 1 per phase. This is feasibility, not full-suite performance proof.

## Design

Apply the existing catalog build/verify role pattern to the existing
`native_session` fixture as an explicit opt-in. Default behavior is
unchanged. Existing runtime_batch remains the only container owner; no
new scheduler, product transport or public API.

- Use independent lazy backend/session instances per pytest worker for
  build and verify. In explicitly isolated runtime mode keep cold processes.
- Reuse the catalog document reset checks before each reused phase:
  changed document identity, no bodies, parameters, timeline, selection,
  active sketch/file or residual components. The same native adapter
  document-generation guard invalidates old results; ordinary execute
  reconstructs the execution context.
- Register each actual case workspace via existing native_case. A shared
  role process is launched in a separately named evidence directory and
  is authorized only for that worker's examples root (plus existing pinned
  runtime grants). This is broader than a single case but restricted to
  explicitly opted-in trusted model tests; never use for sandbox/path
  permission, process isolation, failure or historical migration tests.
- Preserve actual protocol trace by writing each phase's wire exchanges
  and clearing only the completed trace buffer. No fabricated initialize
  or renumbered request IDs. Initial negotiation is observed in the first
  phase of each role; reset evidence belongs to the current phase. Retain
  all launch records through existing runtime-batch reporting.
- Reset or test exception retires the role immediately, preserving failure
  trace. A subsequent eligible case creates a new process; no retry or
  conversion of failed assertions to pass. Session-scoped cleanup closes
  all remaining roles before container cleanup.
- Migrate only the four saved-pattern cases and two Hinge cases, retaining
  all existing model inputs, node identities and independent geometric
  assertions. Their build and reopen phases remain on separate processes.
  Other existing saved-state tests stay cold. No overlap with #664.

## Acceptance

1. Focused native run using current core/assembly selection; verify reset,
   separate role launches, independent persistence and original node IDs.
2. Check actual process launch records and each phase's JSON-RPC evidence
   (no prior-case geometry, exact ID pairing). Confirm model artifacts
   remain case-local and no cross-case workspace leaks. Test isolated
   fallback and failure cleanup before enabling any broader migration.
3. Full primary candidate compares original test inventory, TEST/VER links,
   artifact paths and all geometry/parameter assertions. Compare actual
   process counts and controlled wall time. No claim of 4–8 starts for the
   full suite yet; legacy modules with direct adapter construction need
   deliberate migration.
4. Restore inherited build.yml; integrate only at a compatible milestone.
   Do not modify accepted snapshots or merge a draft with incomplete evidence.
