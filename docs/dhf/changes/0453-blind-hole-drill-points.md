# Change 0453 — Blind-hole drill points (S184)

Refs #967, #1125, #1124. Maintainer approved the proposed public API on
2026-12-16 at 15:44 UTC. Base DEV 4630efa4; accepted S183 archive
4889fe35. SolidCraft 0.61.0 and Docker v0.3.14 unchanged.

## Public contract

Add optional keyword-only `tip_angle_deg: Scalar | None = None` to
Hole, CounterboreHole, CountersinkHole and ThreadedHole. None preserves
the existing flat bottom and serialized intent. A supplied angle is an
included drill-point angle; depth measures to the cylindrical shoulder.
For diameter 10 mm, depth 20 mm and angle 118 degrees the additional
axial reach is 5/tan(59 degrees), approximately 3.004 mm. The exact
angle domain on the pinned engine is (0.115, 180] degrees; 180 is flat.
Require a positive finite blind depth, and reject a point angle for
through-all. Preserve symbolic angle dependencies. The entry recess
and thread options remain independent. Cosmetic tapped holes are in
scope; no new qualification of modeled thread grooves is inferred.

## Evidence and implementation

Direct research #1125 at 9bc3ab88, run 49834273150, passed all four
selected cases (simple, counterbore, countersink, cosmetic M6).
Independent volume and point-classification oracles verified shoulder
depth, cone reach, parameter edits (including 180), unaffected witness
and cold reopen. The upstream command accepts tip_angle as an angle
expression for the existing hole variants; no second cutting operation
or geometry calculation is needed.

1. Extend the existing shared Hole initializer and HoleIR with one
   optional typed scalar field, preserving positional compatibility and
   old serialization. Use a single shared validator.
2. Lower the angle through the existing _hole_options and HoleCommand;
   retain exact receiver, placement, thread and recess semantics.
3. Qualify public construction, invalid inputs, parameter reachability,
   command translation and representative saved geometry for all four
   variants, including face placement and pattern regression.
4. Update API, specifications, verification and changelog; full Draft
   and Ready, controlled DEV integration, permanent acceptance and exact
   archive. No MAIN promotion, catalog change or runtime upgrade.

## Architecture delta

Before and after: one public Hole family with shared initialization, one
HoleIR, one modifier planning branch and one HoleCommand. The added
angle is a value on that existing operation, not a separate drill
feature, cone, receiver hierarchy or backend-neutral kernel.
