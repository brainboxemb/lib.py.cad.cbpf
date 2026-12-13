# Change 0423 — Selected-face Draft (S155)

Refs #999 and research #1000. Baseline DEV 16cdf801; S154 permanent
primary and immutable archive verified, Extended passed. Maintainer
prioritized Draft on 2026-12-12 and requested continuation after the
proposed public example on 2026-12-13. Interpret that continuation as
authorization for the demonstrated initial method, not for unreviewed
additional selection syntax.

## Objective and public contract

Add a receiver-preserving solid Draft, not an extrusion taper. Draft
selected planar faces about a neutral plane, with positive angles
leaning inward along pull and negative angles outward. The neutral
section retains its dimensions. Delegate geometry to SolidCraft.

```python
from cbpf import Axis, Box, Faces, Plane

body = Box(20, 12, 6)
model = body.draft(
    angle_deg=5,
    faces=(Faces.FRONT, Faces.BACK),
    neutral_plane=Plane.YZ.move(x=-10),
    pull=Axis.X,
)
```

Initial implementation: distinct cardinal Faces of the current receiver,
one or several (a Faces value or list/tuple); each must resolve to one
exact observed planar face. Signed nonzero finite angle in degrees,
strictly between -90 and 90; SolidCraft may refuse geometry or angles
near the range limits. Standard and translated standard neutral planes,
including retained scalar dependencies. Axis or Vector pull parallel
or antiparallel to the plane normal; default is the CBPF plane normal.
No rotated neutral plane, oblique pull, inferred selection, arbitrary
point picks, shell-relative or curved surfaces claimed. No automatic
pattern eligibility extension.

Pinned production SCPF bd9f4a4749c72be115eec78637ebf75667770cb1
has taper, shell and edge modifiers but no selected-face Draft method.
This is an additive CBPF capability; no existing method or default
changes, no consumer migration required, no SCPF change.

## Important measured selection limit

Research run 49073688670: all 14 CAD cases passed their independent
assertions, including width/length edits, symbolic neutral offset via
the existing construction-plane feature ID and negative angle edits.
Raw point selection refuses inside, outside and other-body points.
However a point on the top/side edge or corner succeeds and drafts
two flanks, although inspect.classify_points reports only the top.
The same 20 x 12 x 6 prism changes from 1440 to 1230.0272075 mm³
instead of the one-flank result 1335.0136038 mm³. Do not equate that
single returned face with unique selection. Avoid building a new
geometric classifier or a Desktop-specific ray requirement.

For the actual inclined dovetail consumer, review reuse of exact
authored contour side references (existing named profile provenance)
rather than raw points. This selection contract and applied Boolean
repeat eligibility are not silently included in S155. The consumer
remains open until these are measured and accepted.

## Ordered work and acceptance

1. Add immutable Draft intent preserving angle and plane expressions,
   source and direction. Keep frontend and IR backend-independent.
2. Use existing modifier planning, exact observed face names,
   construction-plane binding and strict same-receiver transition.
   No kernel-like geometry calculations. Reject missing/ambiguous
   cardinal faces.
3. Source and adapter tests, public API YAML, executable example,
   independent geometry and saved dimension/angle/plane edits.
   No existing test relaxation. Document limits in CHANGELOG.
4. Full current-head Ready checks, owner-policy integration, permanent
   primary and exact immutable snapshot. No next dependent step
   before acceptance. No consumer or SCPF edits.
