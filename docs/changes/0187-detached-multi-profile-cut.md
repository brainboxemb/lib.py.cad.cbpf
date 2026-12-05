# Change 0187 — Detached multi-profile cut (#440)

Status: implementation candidate, not an accepted step or a snapshot.
The maintainer's affirmative continuation after the proposed bounded #440
repair authorizes work on this candidate. No public API change or roadmap
reordering is inferred. Keep the candidate draft until full evidence and
the next modeling/test-track integration boundary are reconciled.

## Need and production comparison

Accepted Forge DEV S94 source 20199281e7d68dc9833647116fd748861955ae89;
SolidCraft 0.54.1. Production pin 538faa7e999b5b40c111d1a7c105bbceb15c7ce5.
Actual CAD catalog #435 native run 47501706047 reproduces a four-profile
detached housing cut lowered as a new extrusion returning four bodies.
The existing single-new-body guard correctly rejects it. The retained
production replay uses one targeted native extrusion cut; four individual
cuts are only a diagnostic control, not the desired authoring contract.
The separate composite cardinal datum failure remains #349.

## Scope and design impact

REQ-002/008/012/014/027: preserve all public authoring and neutral IR.
Reuse the existing direct applied sketch feature path for an unnamed,
unshifted, unshared finite detached standard-plane Sketch with multiple
authored entities and no sketch patterns, used directly as the right
operand of a cut. Native selected profiles and symbolic plane offset/depth
are preserved. No Python region/topology guessing. Retain the current
single-entity, standalone, named/copied, shifted, patterned, join and
intersection paths. Do not silently drop cutter feature/presentation
intent. Do not broaden the standalone multi-body contract.

The existing ExtrudeCommand bind and applied-feature backend validation
already require the exact target and one surviving body. Keep these
guards unchanged, including no empty/split/orphan result acceptance.
No additional kernel, API wrapper, native query, or generic topology
manager is necessary.

## Ordered checkpoints

1. Pure backend IR planning test: two rectangles, symbolic height/depth,
   one Box and one targeted cut; bind observed sketch/body; preserve
   selection and expressions. Controls for old single/standalone,
   named, copied, shifted, join and intersect paths.
2. One native public test: two distinct rectangular blind cavities in a
   40 x 30 plate. Verify exact one target body, one sketch and one cut,
   independently calculated volume, bounds, both cavity wall/floor
   locations, saved reopen, edits to plate height and cut depth and
   restore. No temporary tools or relaxed tolerances.
3. Cheap gates before native feedback; full current-head primary gate
   before acceptance. Coordinate qualification inventory changes with
   parallel test track #374. Do not publish a second S94 snapshot.
4. Actual four-bay housing consumer requalification in the catalog on
   the next accepted Forge pin; preserve independent STEP and saved
   parameter tests. Do not merge temporary catalog diagnostics.
