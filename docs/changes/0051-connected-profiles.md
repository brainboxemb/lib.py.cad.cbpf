# Change 0051 — Connected line/arc profiles (S27)

Status: proposed for review (#138), after S26, before patterns (#103).

## Candidate authoring API

```python
with Sketch() as sketch:
    profile = sketch.profile(start=(0, 0))
    profile.line_to((40, 0), id="bottom")
    profile.arc_through_to((40, 20), through=(50, 10), id="round")
    profile.line_to((0, 20), id="top")
    profile.line_to((0, 0), id="left")
    profile.close()

model = sketch.extrude(10)
```

Preserve fluent chaining as in production. End of one segment becomes
start of the next. Explicit closure as in production; no automatic
tangency from coincident endpoints. Proposed optional id on each segment
is semantic, scoped to the profile, not a native curve identity.
Support center-point and three-point arcs without tessellation.
Investigate tangent_arc_to as a separately qualified extension; open
chains for fold/path use cases remain a distinct contract to review.

## Native lowering

Keep ordered typed segments and shared endpoints in neutral IR. Batch
maximal consecutive straight segments into one sketch.line points call;
emit native sketch.arc.three_point or sketch.arc.center_point for arcs.
Use observed curve identities and prove connectivity across command
boundaries. Optional authored IDs must be mapped to observed native
identities; no global identity assumptions or invented names. No solver
or polygonal approximation. Test exact arcs, closure, label mappings,
volume, face-attached through cut, save/reopen, command count and timing.

## Production comparison

Pinned production Forge 538faa7e999b5b40c111d1a7c105bbceb15c7ce5 already
provides Sketch.profile(start=...), line_to, arc_through_to,
arc_center_to and close. Its separate Sketch.chain provides open
line/tangent arc paths and finish. Its mixed-chain SolidCraft lowering
emits individual straight segments, while Polygon2D already batches.
Preserve existing connected authoring where feasible and improve
straight-run batching. The proposed per-segment id argument is new.
Public naming, open paths and tangent scope are not approved yet.
