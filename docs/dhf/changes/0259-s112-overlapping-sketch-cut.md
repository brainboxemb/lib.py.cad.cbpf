# Change 0259 — S112 overlapping sketch cut for consumer logo

Refs #574 and catalog #74 / PR #75. Maintainer urgent S112 priority
2026-12-06 18:43 UTC. Baseline dev `ed71d298a4896bb041be89bf8b1a5471e3506b4c`, accepted
S111 archive `575ea086aba4c412cec3821cdd719197708d6bd9`.

## Objective and constraints

Support the declarative material union of crossing closed sketch strokes
in one finite engraving cut, preserving the unengraved enclosed islands.
Do not require the consumer to flatten a union outline or enumerate the
native split regions. Preserve the existing Free/Installed cone
configuration separately; no deformation API (#572 superseded).

Pinned native SolidCraft 0.54.1 source
`c8cf30aafdb524964e11f46a48bc2ccd4009da0f`,
`crates/engine/src/cmd/features.rs` describes default profile selection
as all drawn material with nested holes/islands and excluded regions
enclosed by crossings but held by no closed loop. CBPF already emits
native default for explicit sketch and all for patterned sketch.
This is source evidence, not proof in the pinned container.

## Ordered work

1. Probe existing public API with explicit nine overlapping rounded
   slot strokes and with equivalent two circular sketch patterns
   (six rim edges and three spokes). Use one face-attached sketch and
   one finite native cut; independent area formula and vertical ray
   witnesses for three intact islands, center/spoke and outer plate.
   Save/reopen, edit width and engraving depth, restore. No new API
   unless evidence identifies a real missing contract.
2. Diagnose actual failing layer (neutral authoring, binding, native
   selection or kernel) and fix only the demonstrated problem. Preserve
   existing non-overlap, nested and explicit profile selection behavior.
3. Separately compare the actual historical square-ended nine-stroke
   consumer geometry. Rounded regular-hexagon probe is not original
   STEP parity; do not silently substitute it. Retain the independent
   historical reference and consumer Free/Installed qualification.
4. Full exact-head primary and extended acceptance; archive S112 only
   after the real supported scope is qualified. Consumer handoff
   documents exact source and remaining restrictions.

No unrelated pending test PRs in the urgent probe. S111 immutable.
