# Change 0420 — Delegate absolute Hole placement to SolidCraft

Approved by maintainer 2026-12-12 20:04 UTC. Issue #963. Base DEV
9b49b9713563a002d48ca6191a43db79a4ddf3f5. Research #986, headless run
49019243810 (13 cases, SolidCraft 0.61.0), artifact 16636295607.
Ordinary compatibility integration; retain active step S153 and all
accepted snapshots.

## Objective and approved behavior

Absolute Hole.at(x, y, z) with direction omitted passes the original
position and target directly to solid.hole. SolidCraft decides the
drilling direction and whether the operation is possible. The former
CBPF-only requirement for a unique planar interior is removed. Supported
edge, corner and curved-surface placement and enlargement of a bore
are allowed; SolidCraft may refuse other geometry. Existing valid model
source, explicit direction, Hole.on, depth and other options, public
signatures and neutral IR remain unchanged. Previously rejected entries
can now produce geometry; specify direction when an axis is intended.
Report SolidCraft refusal without fabricating a geometrical diagnosis.

Pinned production comparison: SCPF 127bfc01a03abe3e3590b6366e44162e8a2c846e
already delegates to solid.hole; CBPF additionally retains the original
symbolic coordinates when direction is omitted.

## Implementation and verification

1. Remove only the inferred absolute Hole preflight from SolidExecutor.
   Preserve the exact target binding and downstream feature/body checks.
   The same implementation works for both execution modes; do not add
   a mode selector, retry, approximate geometry or response relabeling.
2. Keep the existing ray helpers and their exact assertions for Boss.on
   shell-floor support. Move their verification ownership to plastic
   support; no Boss behavior change. Desktop ray parity remains a
   separate unresolved requirement for that feature.
3. Replace the approved edge/corner rejection expectations with
   independent half/quarter-bore volumes; retain refusal for off-surface
   positions, add inside/near-off cases, curved surface and bore
   enlargement measurements. Verify original expressions, named target,
   closed body and absence of Hole ray preflight. Existing Bracket
   regression and all other tests remain.
4. Update active specification, API usage, composition cases and
   CHANGELOG. Existing consumers require no source migration.
5. Run focused feedback, then complete current DEV checks. Coordinate
   Windows and Linux real Desktop Bracket on the exact new CBPF revision
   with Remote #253. Headless success alone is not Desktop acceptance.
   Do not promote MAIN or close #963 on that evidence alone.

Status: implementation authorized, execution evidence pending.
