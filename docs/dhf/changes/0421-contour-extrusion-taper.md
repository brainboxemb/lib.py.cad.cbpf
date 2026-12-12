# Change 0421 — Evaluate straight-sided contour draft

| Field | Value |
|---|---|
| Status | Maintainer-approved draft research; integration deferred |
| Issue | #990; related #450, #988 |
| Base | DEV ddf39ffbc533d4d5cf8a1aff35ed95e0ce7fe17b |
| Dependency | SolidCraft 0.61.0 |
| Consumer | Catalog #455 / PR #457 |

## Objective
Allow a designer to use a closed straight-sided Path2D contour with the existing extrude taper_deg argument. The acrylic clamp can then be evaluated without lofts. Draft is a normal offset of the sides, not arbitrary scaling; in particular, a YZ taper also changes the height. The consumer must account for this difference.

## Design impact
Keep the public signature and neutral representation unchanged. Extend the admitted profile family to one closed straight-sided contour without corner radii. Keep all existing exclusions on extents, patterns and selected profiles. Delegate actual offset construction and refusal to SolidCraft; do not generate geometry in Python. Existing valid models do not require migration. Production Forge parity comparison remains to be completed before acceptance.

## Verification and work plan
1. Add a bounded draft candidate to the neutral validation and preserve the existing direct translation. Verify literal and symbolic angle intent and unchanged refusal of arcs and rounded corners.
2. Execute a trapezoid (bases 10 and 6 mm, height 3 mm), extruded 8 mm with -2 degrees. For normal offset d = h tan(angle), the expected cap area is A(d) = 24 + (16 + 2 sqrt(13)) d + (4 sqrt(13)/3) d². The expected integrated volume is h times the same polynomial with the linear and quadratic terms divided by 2 and 3. Check closure, volume and cap area to relative 1e-7; edit angle and height and reopen.
3. Separately test pattern of applied cut and join; preserve exact feature ownership. Do not claim a pattern supported solely because a straight extrusion works.
4. Update API, specification, changelog and consumer only after the actual runtime proof and active-track sequencing. Keep Desktop priority #963 and S153 unchanged. No permanent integration from this research branch until approved sequencing and required checks.

## Non-scope and rollback
No arbitrary contour scaling, arc draft, arbitrary pattern expansion, kernel implementation or production Forge changes. Catalog TEST remains untouched. Revert the draft branch if the direct operation fails. 

## Research checkpoint 1
CI 49021804158, revision 9f7d98320b45ce70880863d0b1c95a5dd501cbe9:
1713 unit tests and all five selected SolidCraft tests passed, including the
trapezoid, cap area, volume, independent angle/depth edits and reopen. The
first CI request was rejected because unit files are not valid library_tests
selectors; the corrected request ran the entire unit layer and one CAD module.
Production SCPF at 8045c309e95d353f0cd58267d608576d4ee322ce uses an actual
solid.extrude taper command for its rectangular Shape.taper contract;
no straight-contour or applied draft pattern evidence was identified there.

## Research checkpoint 2
Evaluate a direct detached drafted contour cut and join as one exact applied
feature when selected for a pattern. Admit the immediate linear join only for
this bounded operand; preserve the existing rectangular and other additive
restrictions. Test each operation on a separate plate, three/two/three count,
pitch and angle edits after reopen, closed body, independent volumes, cap area,
station spacing, and exact single applied feature rather than a body copy or
combine. CI 49022099431, revision 0fb26387ba27b64b4881562b45a42492c1b56c9d: 1713 unit tests and all seven selected SolidCraft tests passed, including both applied linear cut and join patterns. The straight-sided trapezoid is measured evidence, not proof for every concave contour or arbitrary offset. The API descriptions and specification remain unchanged on DEV; integration requires the approved sequencing, complete qualification, and matching API/verification updates. Catalog TEST remains untouched.
