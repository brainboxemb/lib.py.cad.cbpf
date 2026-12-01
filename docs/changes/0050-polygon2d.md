# Change 0050 — Efficient Polygon2D (S26)

Status: approved 2026-12-01 (#136, #138); inline-only naming correction
explicitly authorized before S28 acceptance. S26–S28 snapshots must
be corrected and requalified; no separate modeling step.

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
single simple straight-sided contour. Use `(name, (x, y))` for a named
vertex and its outgoing edge; mix named and unnamed rows freely.
Do not expose a parallel names= or ids= list. Semantic names remain
scoped to the profile, separate from observed native identities. No new regular-polygon,
open polyline, hole/path-index or constraints API. Reject malformed or
nonfinite coordinates, fewer than three vertices and zero-length
edges; do not implement a general planar kernel. Reject
a repeated closing vertex instead of silently creating a zero edge.

## Native lowering and evidence

SolidCraft 0.50.0 sketch.line accepts an array of 2–10000 points and
closed=true; returns ordered curve IDs. Emit one draw command per
polygon, not one call per segment. Use a shared neutral contour IR for Polygon2D and subsequent Path2D,
with ordered straight segments, vertices and semantic labels; retain one
complete boundary identity list. Never invent native curve names.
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
native operation, not a new per-segment abstraction. Named vertices and semantic edge IDs are supported in S26; retain
semantic IDs through the IR and observed binding. Edge selection and
explicit constraints, plane/world compatibility remain deferred. DEV plane selection stays on Sketch.

New typed neutral polygon entity, frontend Shape2D subclass, native
entity translator/command and tests/docs; no generic execution API
change, no production repository changes. Native corner rounding (S27) and Path2D (#138, S28) follow before
patterns/profile selection (#103).

## Rounded corners — second qualification slice (S27)

Maintainer supplied a build123d example with per-vertex radii. Its
Polygon + vertex fillet approach represents a different intent from an
arbitrary mixed line/arc contour. Consider compact vertex shorthand:
`Polygon2D([(0, 0), (60, 0, 5), (60, 20, 2), (20, 20, 8), (20, 40), (0, 40, 10)])`.
A third value would mean the radius of the planar corner, not a Z
coordinate; named-vertex forms could contain the same tuple. The compact tuple is the endorsed design direction; retain sharp
corner semantics independently from the generated fillet arc. Retain the original sharp
vertex and its semantic identity in IR, plus corner radius intent.

SolidCraft 0.50.0 provides native sketch.fillet, selecting a corner
by observed point reference or the two meeting curve IDs. Draw the
closed polyline once, then apply native fillet(s) and retain returned
arc and current line identities. Do not select by nearest point or
compute tangent geometry in Forge. Multiple corners with one radius
can be batched in points (1–500), but the native command makes their
radii equal by constraint; do not silently couple independent authored
radii. Test convex/concave corners, adjacent rounding, impossible
radii, profile identity/closure, exact arcs and extrusion, including
save/reopen and command counts. Native feasibility still needs runtime
qualification. Package approved; correction requires requalification of the affected steps.

See [contour naming and inspection](../design/contour-naming.md) for the
proposed shared semantic naming contract before S26 implementation.

## Explicit correction before S28 acceptance

The maintainer rejected the separate name list on 2026-12-01 and
explicitly authorized correcting S26, S27 and the pending S28 in place.
This is a narrow exception to the frozen-snapshot rule, not a general
permission to rewrite history. Retain the original commits and step
numbers. Correct code, API contracts, examples, IR fixtures and tests;
requalify all three affected snapshots. S26 accepts XY rows, S27 adds
XY-radius rows, and S28 inherits both. Example:

```python
profile = Polygon2D([
    ("a", (0, 0)),
    ("b", (60, 0, 5)),
    (60, 20, 2),
    ("c", (20, 20, 8)),
    (20, 40),
    ("d", (0, 40, 10)),
])
```

Named rows identify the theoretical vertex and outgoing segment in
separate namespaces. Unnamed rows use the existing ordinal counters.
Geometry, native batching, radius semantics and Path2D stay unchanged.
