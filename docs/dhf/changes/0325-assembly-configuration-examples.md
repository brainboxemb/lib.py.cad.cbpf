# Change 0325 — Assembly configuration examples

## Objective
Provide a small executable example of a display with a plate in different
physical positions. Extend the existing configuration API to individual
occurrence suppression only if the pinned native engine supports it.
Approved by the maintainer on 2026-12-08, issue #693, S129.

## Production comparison and scope
Production SCPF at 538faa7e999b5b40c111d1a7c105bbceb15c7ce5 already has
[configuration-position](https://github.com/brainboxemb/lib.py.solidcraft.forge/tree/538faa7e999b5b40c111d1a7c105bbceb15c7ce5/models/configuration-position).
It uses an 80 x 10 x 50 mm screen and an 80 x 2 x 50 mm plate. Native row
activation changes Y/Z placement without rebuilding Python. Port this
example using existing CBPF Assembly, Component, Parameter, at and
configure operations. Add a Rear row. SCPF configuration columns cover
parameters and features, not independent occurrence suppression.

No new configuration system, geometry variants, display-only hiding as
physical suppression, engine upgrade or sheet manufacturing scope.

## Ordered work and verification
1. Port the position example and its API reference link; retain independently
   authored expected neutral intent. Source checks must compile it.
2. Build once, save, reopen, switch Front, Rear, Below, Service and restore
   Front. The fixed screen bounds are (-40,-5,-25) to (40,5,25), volume
   40000 mm3. The plate bounds are (-40,y-1,z-25) to (40,y+1,z+25),
   volume 8000 mm3. Rows use (8,0), (-8,0), (0,-55), (25,0).
   Exactly two closed bodies and unchanged occurrence IDs; native table
   matches on activation. Bounds tolerance 0.001 mm, volume 0.001 mm3.
   Record the native document, row previews and observed results.
3. Inspect pinned SolidCraft 0.57.0 occurrence and configuration contracts.
   Check if independent native occurrence activation is possible, including
   linked definitions. If feasible, prove Front/Rear/Both/None, with
   physical body counts 2/2/3/1, correct bounds, BOM, mass, STEP and
   save/reopen, then expose only the necessary existing API extension.
   If no native route exists, record the exact limitation; do not emulate
   it with hidden bodies, duplicate definitions or zero geometry.
4. Review the example for simplicity. Run focused and full qualification
   according to existing policy; archive only after accepted integration.
   The final retrospective follows permanent evidence.

## Status
Candidate planning. No implementation or native qualification claimed.

## Implementation checkpoint

Ported the public position example with a Rear row and independent native saved-row verification. Candidate only until CI passes. Synchronized disjoint I004 review addition from DEV.

## Focused result and native support boundary

Run [48130449688](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48130449688)
passed static, 1656 unit, 160 integration, docs, 90 selected native and
eight tooling owners. The public position example passed the saved row
sequence with exact physical envelopes, volumes, occurrence identities and
previews. Backend wall time 29.4 s; qualification 78.6 s; artifact
16198598513. Run 48130214736 had an incomplete Given/When/Then test
contract; corrected without changing the assertions. An initial build
request used the wrong collection key and was corrected to the existing
model_collections/risk_reason contract.

SolidCraft 0.57.0 source at 7e2995b7b28dc8bde00ff9159c191839a95634f6:
- [config.rs schema](https://github.com/tangency-labs/solidcraft/blob/7e2995b7b28dc8bde00ff9159c191839a95634f6/crates/engine/src/schema/config.rs)
  and [Column](https://github.com/tangency-labs/solidcraft/blob/7e2995b7b28dc8bde00ff9159c191839a95634f6/crates/doc/src/config.rs) have no occurrence-suppression target.
- [Occurrence](https://github.com/tangency-labs/solidcraft/blob/7e2995b7b28dc8bde00ff9159c191839a95634f6/crates/doc/src/assembly.rs#L338)
  stores transform and expressed moves, not a suppressed state.
- [occurrence.copy](https://github.com/tangency-labs/solidcraft/blob/7e2995b7b28dc8bde00ff9159c191839a95634f6/crates/engine/src/cmd/component.rs)
  adds a persistent occurrence directly, not a suppressible history feature.
- [BOM switched-off logic](https://github.com/tangency-labs/solidcraft/blob/7e2995b7b28dc8bde00ff9159c191839a95634f6/crates/doc/src/bom.rs)
  concerns suppressed definition history with no remaining bodies or child
  components. It does not independently switch linked placements.

This is a source-contract boundary; no successful native occurrence
suppression proof exists. Keep #693 open for the missing capability, and
do not map occurrence IDs to feature IDs, hide geometry, or claim a BOM or
STEP removal. No public API implementation change. Proceed with the
qualified position example as the bounded S129 candidate, subject to full
acceptance. The user prioritized the practical example over a new system.
