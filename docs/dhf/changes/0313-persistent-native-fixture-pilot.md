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

## Focused pilot evidence (2026-12-08)

[Run 48028811569](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48028811569), tested head
`ac4bb7229a7b2e15bbb789755f04c9f2b5dab35a`, artifact 16152407868:
static 6, API 1, integration 150 and native 111 all passed. The source
lifecycle regression covers failure retirement, reset contamination,
role independence, phase evidence, scope rejection and cold fallback.
Two initial cheap failures (format, fake adapter patched after fixture
resolution) were corrected without running native tests.

Actual runtime-batch: 152 launches, zero incomplete sessions or cleanup
errors. Exactly two persistent role launches, both exit 0. Six original
pattern/Hinge cases previously required twelve launches; their twelve
phase traces now use two launches. Each phase has one observed file.new
and the complete reset observation sequence. Request/response IDs match
in all twelve traces; build IDs cover 1..159 and verify IDs 1..145 with
no gaps or artificial renumbering. Each role negotiates only once. The
build and verify traces remain case-local. Focused native wall time 50.3 s
(single worker, mixed collection); no controlled full-suite speed claim.
Full primary qualification remains required before integration.

## Follow-up bounded migration on combined candidate #672

After #672's successful full primary run 48038207591, extend opt-in to
seven existing successful neutral-IR adapter cases: two shell, three
parameter edits (literal/symbolic/component), and two construction-plane
cases (rotated sketch and diagonal mirror). This broadens reset stress
to parameter dependencies, named sketches and components. Preserve
independent build and saved-reopen roles and every original assertion;
the explicit impossible shell and failed parameter invalidation tests
remain cold. No fixture, transport or product API change in this extension.

Use the same existing branch-local full request and exact artifact
comparison. Expect fewer process launches, not fewer tests or measurements.
Verify both role processes per worker, reset traces and exact original
phase command sequences (including #664's already accepted-in-candidate
save omission). Retain previous combined checkpoint separately; the new
head needs fresh full qualification. No merge or milestone ownership.

Expanded seven-case candidate #672, full run 48039824330, artifact
16158881131: all five layers green, exact 1599 unit / 150 integration /
525 native nodes and outcomes unchanged from the earlier combined run.
All 305 TEST IDs, 700 VER/case mappings and 689 exact trace hashes
preserved. Four role processes across two workers exit zero; no
incomplete/preparation/cleanup errors. 811 -> 799 actual CLI launches
(821 on accepted S125). All original command counts and 274 open
paths unchanged; exactly 98 additional reset calls over 14 phases.
Runner 180.97 s / native 112.1 s, slower on a different host than the
earlier 131.16 s / 81.09 s; no controlled speedup claim.

## Next bounded native sheet role migration

S125 runtime artifact maps 55 starts to the sheet continuation module,
all on worker 1. Migrate only the first seven successful saved-model test
functions (eight parameterized cases): pattern suppression/initial
absence, fixed and sketch folds, edge flange, hem, path flange and
perforation. These contracts independently measure formed/flat geometry,
persistent IDs and exact saved edits, not full process restart. Retain
all save/reopen, edit and measurement calls. Keep later semantic
multi-phase reopen and other sheet tests cold. Use existing build and
verify roles; no fixture or production changes. Require exact full
qualification and original wire sequence/evidence comparison. Do not
merge or allocate a modeling step.
