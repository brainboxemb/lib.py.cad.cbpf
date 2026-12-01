# Change 0050 — Efficient Polygon2D (S26)

Status: priority approved 2026-12-01; concrete public contract proposed
for review (#136). No implementation yet.

## Public contract

```python
from forge import Polygon2D, Sketch

points = [(0, 0), (60, 0), (60, 20), (20, 20), (20, 40), (0, 40)]
with Sketch() as sketch:
    Polygon2D(points)

model = sketch.extrude(10)
# Independent equivalent: Polygon2D(points).extrude(10)
```

Arbitrary ordered local XY vertices, implicitly closed. Convex and
concave contours. Keep the existing Shape2D move semantics (independent
value outside Sketch, entity update inside). Plane belongs to Sketch,
including datum and actual Face support from S25. Initial scope: a
single simple straight-sided contour; optional semantic segment IDs
via Polygon2D(points, ids=[...]) with one unique ID per outgoing edge.
Also review production named-vertex shorthand `(name, (x, y))`, which
labels the vertex and its outgoing edge. Named and unnamed forms cannot
mix, nor can named vertices and explicit ids. IDs remain scoped to the
profile, separate from observed native identities. No new regular-polygon,
open polyline, hole/path-index or constraints API. Reject malformed or
nonfinite coordinates, fewer than three vertices and zero-length
edges; do not implement a general planar kernel. Propose rejecting
a repeated closing vertex instead of silently creating a zero edge.

## Native lowering and evidence

SolidCraft 0.50.0 sketch.line accepts an array of 2–10000 points and
closed=true; returns ordered curve IDs. Emit one draw command per
polygon, not one call per segment. Keep one typed polygon IR entity,
one complete boundary identity list; never invent native curve names.
Do not triangulate or approximate the contour. Use native profile
diagnostics for invalid/self-intersecting contours. Report unsupported
backend limits explicitly. MitCAD lowering not qualified in this step.

Test convex and concave geometry, independent and scoped authoring,
translation, standard and native face-supported sketches, finite
extrusion and same-source through cut. Verify returned curve identities,
closed profile, area/volume, save/reopen, command count for 4, 20 and
100 vertices (one draw command each). Record native execution timing
as evidence, not a brittle wall-clock threshold. Existing Rectangle2D
and Circle2D contracts remain unchanged; retain independent IR and
connector fixtures, native regression and API docs.

## Production comparison and impact

Pinned production Forge 538faa7e999b5b40c111d1a7c105bbceb15c7ce5
frontend/profiles.py already implements Polygon2D(points, *, plane="XY",
ids=None, world=False), including named vertices and segment IDs;
backends/solidcraft/sketch.py already lowers it to one sketch.line
closed=true with the full ordered points list. Preserve the efficient
native operation, not a new per-segment abstraction. Named vertices and semantic edge IDs are now proposed in S26; retain
semantic IDs through the IR and observed binding. Edge selection and
explicit constraints, plane/world compatibility remain deferred. DEV plane selection stays on Sketch.

New typed neutral polygon entity, frontend Shape2D subclass, native
entity translator/command and tests/docs; no generic execution API
change, no production repository changes. Connected mixed line/arc profiles (#138, S27) follow before
patterns/profile selection (#103).
