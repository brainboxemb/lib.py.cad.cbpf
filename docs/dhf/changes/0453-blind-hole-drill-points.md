# Change 0453 — Blind-hole drill points (S184)

Refs #967, #1125. Maintainer approved the public proposal on 2026-12-16
at 15:44 UTC. Base DEV 4630efa4, accepted S183 archive 4889fe35.

## Public contract

Add keyword-only tip_angle_deg: Scalar | None = None consistently to
Hole, CounterboreHole, CountersinkHole and ThreadedHole. None preserves
the existing flat bottom and serialized intent. A supplied angle is
the included drill point angle in degrees, in (0.115, 180]; 180 is flat.
Require finite blind depth, not through_all. Depth measures the full
diameter cylindrical reach from the entry; cone adds r/tan(angle/2)
beyond that reach. Recess dimensions and thread depth retain their
existing meanings. Keep the scalar expression editable. For a 10 mm
bore, depth 20 and angle 118, total reach is about 23.004 mm.

## Existing ownership and acceptance

Extend the shared Hole initializer and HoleIR with one optional
orthogonal angle, not a new subclass or mutually exclusive recess
option. PlacedHole keeps its existing ownership, copying, application,
composition and pattern behavior. The existing SolidCraft hole
translator emits tip_angle using angular expression conversion; no
extra cone operation or executor. Preserve omitted-field payloads.

Direct #1125 run 49834273150 at 9bc3ab88 passed all four modes with
analytic volumes, point classification, independent size/depth/angle
edits, 180-degree transition and saved reopen. The production candidate
must qualify the public path independently, including face attachment,
patterns, invalid inputs and exact target scope. Update API records,
specification and changelog. Full Draft, Ready and permanent evidence
are required; no runtime or MAIN change.

## Focused public acceptance

Run 49852962302, head 305812c1, passed all five selected layers and
all nine new CAD cases: the four constructors with absolute and face
placement and one face-attached linear pattern. Each case checks
analytic volume and point classification through saved angle edits;
individual holes also cover independent depth and (where explicit)
diameter changes. The 180-degree flat transition and restoration pass.
The two earlier candidate runs 49852565882 and 49852811929 stopped at
formatting; both corrected without changing geometric assertions.
The product implementation changes only the three existing owners
(frontend, HoleIR and the modifier options translator). Full Draft
qualification remains required. Cosmetic M6 is measured; physical
modeled-thread combinations are not independently qualified here.
