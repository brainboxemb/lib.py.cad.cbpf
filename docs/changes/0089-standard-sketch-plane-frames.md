# Change 0089 — intuitive standard sketch plane orientation

Maintainer approved priority and direction 2026-12-03, #268. S66 follows accepted S65; Text2D and subsequent reservations move one step.

## Public contract

Sketch-local +u/+v always follow Right/Up. The named standard planes use positive named world axes in that order. Right-handed normal = u × v.

| Plane | Right | Up | Positive extrusion |
| --- | --- | --- | --- |
| XY | +X | +Y | +Z |
| XZ | +X | +Z | -Y |
| YZ | +Y | +Z | +X |

Only XZ changes from the previous documented convention. Keep XY and YZ behavior, Direction.BOTH total width, arbitrary attached sketch frames and local path direction semantics. Never compensate via plane-specific Up/Down behavior. One neutral frame definition should feed lowering and any local/world transforms; native backend must implement it, not assume a runtime plane label has identical orientation.

## Impact and migration

REQ-010/002/012/014: public frame correction is intentionally breaking for XZ; existing accepted snapshots remain immutable. Audit sketches, profiles/picks, arcs, placements, patterns, mirror, signed extrusion, named topology and references; preserve geometry of existing regression sources by adapting local coordinates and signed normal-dependent depths together. No blanket sign rewrite of world coordinates or face-oriented sketches. REQ-013/015: validate saved native edits and separately qualify backend capabilities. REQ-005/021: publish axis table, local ASCII and explicit migration notes. REQ-022/024: new independent snapshot only. Production Forge and external consumer repositories read-only.

## Acceptance

- Source inventory with exact affected model/fixture paths; classify intentional change versus geometry-preserving migration. Bracket #344 and Wall Hook #253 are mandatory independent references.
- Asymmetric local contours using all four directions and closure on XY/XZ/YZ; compare actual native axes, world vertices/bounds, positive/negative/BOTH extrusion, profile picks, arcs, named edge selection and saved dimension edit. Include reference/face sketches unchanged and applicable Mitcad checks.
- Preserve independent production comparison of Wall Hook and migrated existing expected geometry; no weakening of assertions or historical snapshot writes.
- Full exact-head gate, ordered integration after S65. No external consumer pin changes without their own independent qualification.

## Scope

This is a coordinate convention correction, not a new Plane API for arbitrary orientation or a change to global 3D move. Text2D and Shell retain their existing separate design reviews.
