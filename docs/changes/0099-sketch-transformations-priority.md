# Change 0099 — prioritize sketch transformations, defer general open paths

Maintainer clarification 2026-12-03: why are open paths and arcs ahead of
the previously prioritized sketch transformations? Actual HUB75 Center
Coupler source has four **closed** guide contours, each with six
center/end arcs and four lines. It needs one authored contour with native
mirror-of-mirror and independent entity transformations, not an open wire.

Restore S75 Sketch Transformations (#303), followed by S76 Tube, S77 Pipe,
S78 Revolve, S79 Loft, S80 Sweep, S81 HUB75 Center Coupler qualification.
Remove the standalone open-path/additional-arcs reservation. Preserve the
proposal for future concrete requirements. Pipe/Sweep may require open
curves; qualify their minimum path contract only when established.

Within S75, first inspect and qualify existing closed Path2D and native
sketch.mirror with actual curved geometry. If exact symbolic center/end arcs
cannot be expressed using the existing contract, review and qualify just
that bounded closed-contour addition as part of the consumer-driven step.
No general open-chain IR, tangent/sweep arc vocabulary or sketch modifiers
by default. This is a priority correction, not approval of any unreviewed
public API. Preserve all accepted snapshots and current S73/S74 repairs.
