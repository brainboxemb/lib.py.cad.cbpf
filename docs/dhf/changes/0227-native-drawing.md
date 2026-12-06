# Change 0227 — S108 native drawing parity

Status: implementation started on maintainer direction 2026-12-06. Issue #522.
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
No new template, dimension type, export API or manufacturing operation is
authorized here. Keep explicit export separate from authored sheet operations;
review the production artifact shape and existing approved Forge export
contract before changing any public execution interface.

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
4. Implement native sheet lifecycle after model construction, using observed
   IDs and the same session. Preserve native error and cleanup contracts.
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

Documentation projection #525/#534, release packaging, test tooling #374
and consumer work proceed independently. Do not edit their owned files or
block S108 implementation on documentation branch deployment. Coordinate
any shared qualification or merge window, refresh against dev before final
acceptance, and retain all previously accepted S107 evidence. Main is not
changed by this step. No native qualification or completed Drawing claim
until actual evidence is reviewed.
