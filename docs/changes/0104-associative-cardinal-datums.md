# Change 0104 — associative cardinal datum support (Step0082)

Approved continuation by maintainer 2026-12-04: prioritize consumer blocker
#349 (CAD #380), temporarily disable the suspect Tube native family and
ellipse Shell regression, then reserve Step0083 for documentation/review.
Do not resurrect the superseded Center Coupler Forge prototype.

## Contract and design impact

Keep Reference (semantic authored datum) separate from Face (unique observed
topology selector). A reference retains its immutable authored owner; later
protrusions on the receiver must not change a historical datum. The current
body's cardinal datum must describe that body's own support, not silently
reuse its first operand. Explicit ambiguous Face diagnostics are unchanged.

First implement the consumer-critical cap route: standard XY/XZ/YZ extrusions,
positive/negative/symmetric/interval extent, symbolic offset/thickness and
relative translation. The two cap normals are the corresponding world cardinal
directions of an unrotated standard sketch. Tangents follow the existing
cardinal convention. Build a neutral scalar origin and rigid basis; lower
the origin as native expressions in a component sketch plane. Validate actual
native frame, join/cut the current receiver, and never reconstruct an old body
or select an arbitrary current face. Historical reference owners must belong
to the exact untransformed left material history for direct finite join/cut.
Existing primitive and unique Face paths remain intact.

This first slice does NOT implement arbitrary contour side extrema, rotated
owners, or general composite current-body support. Keep #349 open until all
its requested cases and consumer qualification pass. Do not silently use a
bounding box measured at initial values as a symbolic datum. Separate unit
and native integration proof, including native save/edit/restore.

## Temporary test hold

The maintainer explicitly authorizes switching off the native Tube family
and the slow true-offset ellipse Shell test. Preserve them in the excluded
inventory with a performance-hold explanation, not a deletion or a pass.
Source API, unit and other Shell coverage stay active. Native documentation
evidence for held cases must not be inherited or fabricated; report not
verified for S82 if no native result is produced. Diagnose RPC/kernel timings
and re-enable only after the performance cause is understood. Preserve S81.

## Ordering

S82 consumer blocker and temporary test hold first; S83 documentation/test
review next, after S82 acceptance. Keep consumer #380 independent and provide
an exact accepted revision only when qualified. No production Forge changes.
