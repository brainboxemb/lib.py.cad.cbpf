# Change 0058 — S35 native shape patterns

> Public pattern signatures are superseded by approved [change 0059](0059-pattern-api.md).
> Earlier native evidence remains valid; the internal IR and lowering are unchanged.

Status: roadmap approved 2026-12-01; named feature reference API approved
2026-12-02; native feasibility passed; implementation pending.
Depends on accepted S33/S34. Do not silently extend single-body downstream
contracts to multi-body results.

## Native contracts in SolidCraft 0.50.0

solid.pattern.rectangular accepts features, bodies or components; count1,
spacing1, dir1, optional second direction, extent/spacing modes.
solid.pattern.circular accepts features, bodies or components, count,
axis (including origin/direction), angle, alignment and reversal.
solid.pattern.path accepts features/bodies/components, path_sketch, ordered
path curve IDs, count, spacing or distance, start or start_fraction and
orientation. Quantities include original. No direct per-instance suppression
field in 0.50.0 or 0.52.0 describe schemas. Do not simulate suppression by
rebuilding bodies. Verify native results and actual history names first.

## Native feasibility evidence

PR #164 run 46743892053 passed 136 native tests. Artifact 15539304839
contains native models, initial/edited centers and timeline definitions.
Rectangular body 4x2→6x2: 8→12 closed bodies, original and previous
instance names retained. Circular body 4→6 around Z, radius 30 unchanged.
Open two-segment path body: pitch 30→50 mm, four copies including original,
last center moves from (90,0,0) to (120,30,0). Rectangular through-cut
feature 4→5: one plate retained; feature source name resolved from observed
feature ID through timeline.inspect; native history stores source feature ID.
No predicted names. All four probes save/reopen and edit. Native suppression
remains unqualified; no direct instance suppression schema.

## Approved body and feature authoring forms

Retain production Forge's explicit feature-source idea (pinned revision
538faa7e999b5b40c111d1a7c105bbceb15c7ce5), but distinguish a pattern of
whole bodies from a repeated native cut feature.

```python
seed = Box(20, 10, 5)
model = seed.linear_pattern(count=5, spacing=40, direction=Axis.X)

# Two directions in a named plane:
model = seed.rectangular_pattern(
    count=(5, 3), spacing=(40, 30), plane=Plane.XY
)
```

A body pattern creates multiple distinct native bodies and one native
pattern history operation. Initial acceptance is terminal model output;
downstream operations requiring exactly one body must reject the group
rather than assume a body or flatten a native copy to a rebuild.

```python
plate = Box(200, 80, 10)
cutter = Cylinder(d=8, h=20).move(x=-45)

with feature("hole") as hole:
    plate = plate - cutter

model = plate.linear_pattern(
    feature=hole,
    count=4,
    spacing=30,
    direction=Axis.X,
)
```

The maintainer explicitly approved this distinction on 2026-12-02.
A Shape is the body result; the feature context yields a semantic reference
to exactly one authored history operation. The context does not create
another body. Author helper/cutter/sketch geometry outside the scope.
Bind a reference only to its owning history; reject empty or ambiguous
scopes, duplicate names in the same owner, foreign/unused references and
operations without a qualified native single-feature lowering. Resolve
the actual native feature ID/name after execution, not a predicted label.
Without feature=, a pattern copies bodies. With feature=, it repeats the
specified existing history operation. The initial contract is one named
feature; future multi-feature selection and suppressed=True/configuration
behavior require separate qualification. Same distinction applies circular/path patterns. Components remain a
separate occurrence contract (S32), not implicit body patterns.

Path source requires ordered native curve references to a real sketch.
For the already approved path= argument, use a completed Sketch containing
one existing closed Path2D/Polygon2D contour on a principal plane.
This is the bounded first implementation, not a new path authoring API:

```python
with Sketch("Path") as path:
    Polygon2D([(0, 0), (120, 0), (120, 60), (0, 60)])

seed = Box(10, 6, 4)
model = seed.path_pattern(path=path, count=4, spacing=30)
```

The native path follows authored contour order, uses the observed curve
IDs of that sketch, and keeps copy orientation identical. Count includes
the seed, spacing is along the path. Do not silently add an open contour
to the existing closed Path2D contract. Open-path authoring, face-attached
paths, multiple boundaries, rounded-path ordering, tangent orientation
and shifted path starts require later review. The previous native open
two-segment probe is evidence of kernel ability, not public authoring
support. Do not lower a path to manually sampled transforms.

## Qualification plan

- Native feasibility: body pattern results, world-space volumes/positions,
  associative count and spacing changes, actual native feature identity;
  repeated cut feature (one target body), circular axis/angle and path chain;
  save/reopen. Verify whether native feature IDs can be resolved without
  backend name prediction and whether pattern count changes retain body IDs.
- Neutral IR: explicit source kind, typed count/spacing/angle/axis/path,
  dependency identity, result cardinality; no live backend handle in IR.
- Backend planner: distinguish one-body feature pattern from multi-body
  terminal body pattern, actual native source bindings and result validation.
  Preserve existing copy and Boolean behavior; explicit unsupported downstream
  multi-body operation diagnostics.
- API and examples: consistent linear_pattern/rectangular_pattern/circular_pattern/path_pattern
  naming; original-inclusive counts; compare old Forge syntax and limitations.
  Native per-instance suppression remains feasibility item.

REQ-002/008/012/013/014/016/021/024/027. Named feature references and core pattern signatures are approved. Initial
path= uses an existing closed contour sketch; open path authoring is a
separate design decision. No speculative configuration or general history
framework. The path binding candidate must pass native qualification.
