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

## Integrated source and measured evidence

PR #987 merged to DEV at ddf39ffbc533d4d5cf8a1aff35ed95e0ce7fe17b.
Ready run 49020624420 passed all current-head checks: 1711 unit,
479 source integration, 539 tooling and 691 SolidCraft primary cases.
The initial Ready run 49020438977 failed a Ruff formatting assertion;
the backend was blocked and the dependent evidence check failed.
The assertion and the geometric criteria were preserved; formatting
was corrected and the complete run repeated.

Permanent DEV run 49021276968 passed, publishing build/dev
27e251994c2ab88c866a263e421ccf3727216d92 and the exact current/step0153
manifest. Extended run 49021836797 passed. S153's accepted snapshot
remains unchanged. The matched API reference has blob
352d95913cb41acef8b43107c234c175661c0a2e.

The independent Bracket witness in the old and new permanent build
traces has identical bounds, nominal volume (22385.30976972615 mm³)
and all four saved-edit volumes. Its initial session has 29 requests
before the change and 25 after: two fewer model.faces requests and
two fewer view.pick requests; solid.hole remains two. This includes
session startup, measurement, save and preview. It measures command
count, not a controlled elapsed-time benchmark. Executor source is
52 lines shorter.

Status: integrated and verified on headless SolidCraft 0.61.0. Actual
Desktop acceptance of the unchanged catalog Bracket is separate
Remote PR #283 (candidate pin matches this source; no product pin
change). Boss.on retains its support check and is tracked in #989.
Research PR #992 is diagnostic only. No new milestone or MAIN promotion.
