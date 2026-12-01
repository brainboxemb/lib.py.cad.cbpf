# Change 0051 — Declarative Path2D (S28)

Status: maintainer endorsed the direction on 2026-12-01 (#138);
concrete edge cases and native qualification remain to be resolved.
Supersedes the earlier candidate Sketch.profile fluent builder.
After S26 Polygon2D and S27 native corner fillets; before patterns.

## Public design

```python
profile = Path2D([
    Start(0, 0),
    Right(60, name="bottom"),
    ArcBy(through=(5, 10), end=(0, 20), name="curve"),
    Left(40, name="shoulder"),
    Up(20, radius=2, name="inner"),
    Left(20, radius=5, name="top"),
    Close(name="left"),
])
model = profile.extrude(10)
```

Also support LineTo(x,y), LineBy(dx,dy), Up/Down/Left/Right(distance)
and ArcTo(through=..., end=...). Absolute and relative elements can
mix. ArcBy through and end are both relative to the arc start.
Keep paths as a declarative ordered list of typed authoring elements,
not an independent mutable sketch-builder API. Support normal Shape2D
usage outside and inside Sketch, including face support.

Radius on an incoming operation rounds its transition from the
preceding segment at the theoretical vertex; it does not change
subsequent absolute/relative positions. Close adds a closing line if
needed; Start radius denotes the final-to-first transition. If the last endpoint already equals Start, Close adds no line and
consumes no line number; reject a name or radius on that no-op Close.
Start radius is the final-to-first transition. First radius slice is
line-line corners only (including the closing corner); defer rounding
line/arc or arc/arc junctions. ArcTo and ArcBy describe explicit
three-point arcs, not corner fillets. Generated fillet naming follows
the shared naming document.
Do not imply tangent constraints from a three-point arc. Initial
explicit arcs are three-point arcs; review center/tangent forms and
open paths later. No silent loss of prior production functionality:
document deferred contracts.

## Shared IR and native lowering

Polygon2D and Path2D normalize into one neutral typed contour IR:
ordered vertices, segments, authored semantic labels and corner radii.
Normalize direction helpers to relative lines. Preserve author intent
and leave room for future parameter expressions, without adding a
parameter engine. No separate translator per direction helper.
Batch maximal consecutive line runs in sketch.line; use native
sketch.arc.three_point and sketch.fillet with observed identities.
Do not tessellate arcs, guess a nearest vertex, or calculate tangent
geometry in Forge. No silent equality constraint between independent
radii. Validate connectivity and closed profiles, record command counts,
native volumes, actual arc identities, save/reopen and attached cuts.
One shared contour translator and identity-binding path.

## Production comparison

Pinned production Forge 538faa7e999b5b40c111d1a7c105bbceb15c7ce5
has Sketch.profile(start=...), line_to, arc_through_to, arc_center_to
and close; separate Sketch.chain handles open line/tangent paths.
DEV intentionally proposes declarative Path2D with relative directions,
labels and rounding, instead of duplicating the fluent builder.
Production mixed-profile lowering emits individual lines; DEV batches
straight runs. Open chains, center/tangent arcs, explicit constraints
and old fluent signature compatibility are deferred, not claimed.

See [contour naming and inspection](../design/contour-naming.md) for the
proposed shared naming contract; the proposed name= spelling supersedes earlier id= examples.
