# Change 0227 — S108 native drawing parity

Status: accepted 2026-12-06. Issue #522; merged PR #539 at b1e856fa.
Permanent primary 47661322825 and extended 47661887362 passed; immutable
snapshot/step0108 at 8beff013, exact source tree verified.
S107 is accepted and promoted to main; immutable snapshot/step0107 is
dc18a8448bc26abc7b377490ef59a676cc71464c. Development starts from
c63d4242e59439a083ebd3fb648fb578d1390be4 (including #533). Production
parity pin: brainboxemb/lib.py.solidcraft.forge@538faa7e999b5b40c111d1a7c105bbceb15c7ce5.

## Design impact

Restore the existing production DrawingView, DrawingNote, DrawingRevision,
DrawingDimension and with_drawing authoring contract for SamplePlate and Wall
Hook. Production uses a one-occurrence assembly for standalone presentation.
CBPF distinguishes named reusable Assembly definitions from unnamed final
document selections; preserve final root identity, placements and geometry.
Do not place drawing layout in ComponentIR definitions. Resolve targets
against the final model ownership and observed native occurrence/view IDs,
not predicted IDs. Reuse the existing neutral IR and execution boundaries.

Production supports standard front/top/right/iso, view positions/scale/shaded
style, sheet properties, compact title blocks, revision rows, notes and
linear/face/radial dimensions. Preserve its defaults and validated subset.
No new template, dimension type, export format or manufacturing operation is
authorized beyond the approved Drawing/export contract. The maintainer already
approved explicit `create_drawings(model)`, selective `create_drawing(model,
name=...)`, and synchronous `export(source, filename)` in #522 comment
7455194413. `with_drawing` declares intent; `execute(model)` creates only 3D
geometry; creation, inspection, save and export are separate actions in the
same persistent session. Model result STEP/STL/PNG and drawing result PDF/PNG
use the same entry point, dispatched by source kind and suffix. Reject invalid
formats and stale/foreign handles before native side effects; no backend IDs
or native tool calls in consumer build code. The revised contract below
supersedes separate save and screenshot as the primary output interface.
Flat-pattern DXF and unapproved new formats remain deferred.

## Work plan

1. Inspect pinned production drawing values, assembly normalization and native
   command sequence; inspect existing probe/522-native-drawing evidence.
   Compare CBPF final-root ownership, model serialization, native occurrence
   mapping, backend command contracts and explicit output boundary.
2. Resolve #535 in this candidate with a deterministic namespace-only
   adaptation of the byte-verified extended Simple MFT fixture. Record
   original and candidate identities, preserve every independent reference
   and geometry/parameter assertion. No compatibility package.
3. Port drawing value validation and final-model intent; cheap unit/integration
   tests cover invalid targets, duplicate names/paths, defaults, views,
   dimensions, and multiple sheets without mutating geometry or definitions.
4. Implement explicit native sheet creation after model construction, using
   observed IDs and the same session; implement the approved generic export
   dispatch and explicit inspection. Preserve native error and cleanup contracts.
   Confirm export artifacts against production and actual catalog use.
5. Native neutral-IR acceptance: default drawing plus richer representative
   drawing of known 80×50×8 plate and known hole diameter; check native
   geometry, dimensions, notes, metadata, multiple drawings, save/reopen,
   actual PDF/PNG/inspection and visual evidence. Keep expensive cases
   bounded and separate source-validation tests.
6. Exact head/base primary qualification, review and policy merge to dev;
   verify permanent qualification and immutable S108 snapshot. Extended
   #535 remains independent of primary qualification, but must be green
   before claiming extended parity or releasing v0.1.0.
7. Actual SamplePlate and Wall Hook adoption is consumer-owned and independent.

## Parallel work

Documentation projection #525/#534, release packaging and consumer work
proceed independently. The maintainer parked the T10 audit and further test
infrastructure #374 until Drawing acceptance; retain recorded findings and
all required existing qualification gates. Do not edit their owned files or
block S108 implementation on documentation branch deployment. Coordinate
any shared qualification or merge window, refresh against dev before final
acceptance, and retain all previously accepted S107 evidence. Main is not
changed by this step. No native qualification or completed Drawing claim
until actual evidence is reviewed.

## Source implementation checkpoint

Drawing metadata is neutral, immutable final-model intent. A standalone
Component.with_drawing returns the same component (rather than synthesizing
an assembly), preserving the component's root identity and its configuration;
unnamed Assembly selection targets one exact member. Existing consumer syntax
and explicit/implicit root collection are retained. The final model serializes
targets by identity index. Paper/model picks are numeric initial selections. Unlike production's implicit
scalar evaluation, use the existing CBPF num() helper for expression-valued
picks; the native associative dimension then follows the actual geometry.
The executable example exercises this explicit conversion and the saved native
dimension test checks subsequent edits. No new implicit conversion or dependency
mechanism is introduced. Native execution and export remain separate actions.

## Maintainer-approved output revision (2026-12-06 12:50 UTC)

Use canonical realized handles Design and Drawing, and one synchronous
Forge.export(source, path=None, *, format=None, view="iso", width=800,
height=600, grid=False, axes=False). A path selects file output and returns
an absolute Path; no path requires format and returns bytes. Set the output
root with set_export_dir(directory), defaulting to current working directory.
Relative paths use that root, absolute paths are honored, parent directories
are created, and contradictory format/suffix is rejected. Design formats:
sc, step, stl, png; Drawing formats: pdf, png. PNG render options apply only
to Design. Memory export uses native PNG bytes or a temporary file within
the authorized backend workspace, removed after reading; no additional CAD
process. Native SC saving may update native document name/path, including when a temporary
file is used for memory output. This is an explicit limitation: do not use
SC memory export as a side-effect-free snapshot of a linked document.
Embedded output remains host-owned and is rejected by the guest adapter;
no transport/ABI expansion is included. For existing catalog STL parity,
quality (standard/fine/finest) or chord_mm (0.001..1000) is optional and
mutually exclusive, forwarded only for STL.
Keep old save/screenshot and ExecutionResult names as compatibility entry
points during migration, not additional recommended output APIs. Do not
weaken filesystem permissions. Test actual file and memory output, wrong
format, stale handles, configurable paths, cleanup and native reopen.

Completion includes chronological history and retrospective, with measured
CI durations, elapsed checkpoints, source pins, retries and failure causes,
review of correctness/efficiency and explicit unresolved limitations.
Working chronology and failures are retained in PR #539, comment 7458919538.
Final [Step0108 development review](../history/reviews/step0108-native-drawing.md)
was written after permanent qualification and archive verification.
