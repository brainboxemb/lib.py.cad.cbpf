# P2 / S148 preparation — Driving sketch dimensions

Design proposal, not an accepted API. Maintainer-approved S147–S153 order
is in DEV plan #959. S147 Change 0413 provides the internal reference
contract; do not implement dependent behavior until its permanent
qualification and archive are verified. This is a library-wide review
following #957, not a catalog change. Baselines: CBPF S146
`a83d22e711fe6c396de14fe66989fc1622db099e`, production SCPF
`bd9f4a4749c72be115eec78637ebf75667770cb1`, SolidCraft 0.61.0
`4779e45a4dc7e81bded1b43a708281fc55cd3988`.

## 1. Existing behavior and why a radius-only helper is insufficient

The current CBPF contour IR uses fully authored coordinates, line
segments and three-point arcs. Explicit scalar coordinates drive geometry;
they are not merely approximate starting values. The existing
[contour translator](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a83d22e711fe6c396de14fe66989fc1622db099e/src/cbpf/backend/solidcraft/translators/primitives2d/contour.py)
lowers those values to polylines and exact three-point arcs.
The [sketch executor](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a83d22e711fe6c396de14fe66989fc1622db099e/src/cbpf/backend/solidcraft/executors/sketch.py)
binds returned curve IDs in one ordered boundary at a time, then runs
specialized fixing and finishing constraints. It already rejects duplicate
curve IDs, unexpected construction and unsuccessful solve responses.

Production SCPF
[Sketch.segment / length / horizontal / vertical](https://github.com/brainboxemb/lib.py.solidcraft.forge/blob/bd9f4a4749c72be115eec78637ebf75667770cb1/cadlib/src/scpf/frontend/sketch.py)
has explicit polygon-owned segment handles and driving straight-line
length and orientation. Its
[neutral SketchRelationsIR](https://github.com/brainboxemb/lib.py.solidcraft.forge/blob/bd9f4a4749c72be115eec78637ebf75667770cb1/cadlib/src/scpf/ir/sketch.py)
uses local point and line indices. Its
[SolidCraft lowering](https://github.com/brainboxemb/lib.py.solidcraft.forge/blob/bd9f4a4749c72be115eec78637ebf75667770cb1/cadlib/src/scpf/backends/solidcraft/sketch.py)
emits explicit orientation and length constraints after creating a closed
line loop. This is a useful parity baseline, not a reason to duplicate
the point graph or inherit its polygon-only restriction permanently.

SolidCraft
[dimension schema](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/schema/sketch_dimension.rs)
accepts exact curves/points/local axes with explicit dimension kinds.
[Typed creator tests](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sketch_dimensioned_tests.rs)
show line length and angle edits across quadrants, signed arc sweeps
with preserved logical endpoint identity, and typed three-point radius
and sweep. These are upstream source assertions, not a new CBPF run.

A driving dimension must operate on genuinely available degrees of
freedom. Adding an extra radius constraint to a completely specified
three-point arc can be redundant or inconsistent. Do not silently
reinterpret existing coordinate expressions as disposable guesses. The
author must explicitly choose a solver-controlled source and supply
the independent driving relationships. Do not use a model-specific
square-root formula to bypass that choice.

## 2. Public usage design alternatives

Prefer the production-compatible owner-scoped selection and an explicit
general dimension operation; do not choose a final spelling solely for
one consumer. Example below is a design sketch, not currently runnable.

```python
with Sketch("Section", plane=Plane.XY) as sketch:
    # Explicitly mark the source as solver-controlled; these are seed points.
    profile = Path2D([
        Start(0, 0), LineTo(20, 0, name="base"),
        ArcTo(end=(20, 20), through=(30, 10), name="round"),
        LineTo(0, 20, name="top"), Close(name="side"),
    ])
    sketch.solve_geometry(profile)  # proposed opt-in; name not approved
    arc = sketch.segment(profile, "round")
    sketch.dimension(arc, kind="radius", value=radius_mm)
    # Anchor and other geometric relations belong to the same sketch.
```

Alternative: opt in when creating a relational path rather than with
an explicit sketch method. Compare that with reusing
`profile.segments["round"]`, whose current purpose is boundary
selection and whose generated fillet indices differ from original
segment indices. Keep old boundary selectors compatible. A single
owner-scoped handle contract may accept an exact authored source/member
or a compatible existing handle, but not a bare globally ambiguous
name. Retain the production `sketch.length(segment, value)` use case;
review whether it is the public convenience form of the same typed
dimension or whether only one public spelling is needed. No independent
radius-only geometry builder.

### Separate seed from authored engineering dimensions

Use explicit opt-in per geometry source, not a silent sketch-wide
mode switch. A related source's seed coordinates are finite numbers,
used only for initial solver geometry; they are not published as
driving scalar parameters. A symbolic coordinate from the old API
must remain a driving coordinate or be refused in the new seed mode
with a clear diagnostic. It must not be evaluated and discarded.
Existing explicit geometry in the same sketch retains its contract.
The relation set must declare anchoring and intended remaining
freedom. In the first CAD witness require a fully constrained result
using a bounded placement policy; defer general partially constrained
finished solid behavior to S149/S150 review. An underconstrained sketch
may be a valid intermediate solve state, but it is not acceptance of
an independently editable finished solid.

## 3. Neutral representation proposal

Retain `SketchIR.entities`, `open_chain` and existing optional fields.
Use S147 references, not a second registry of lines, points or curves.
An optional relation field contains explicit seed source addresses and
ordered typed dimensions; absent relation data yields the exact old
wire representation. Each dimension references one exact original
curve for the first scope. Length/radius/diameter are length roles;
angle/sweep are angle roles. The existing parameter walker uses field
metadata, so a single generic scalar field with dynamically selected
units would accidentally classify angles as lengths unless extended.
Prefer typed length and angle dimension values with static field roles
rather than a second unit-resolution path.

Illustrative wire shape (proposal only):

```json
{
  "seed_sources": [{"kind": "entity", "index": 0}],
  "dimensions": [
    {
      "kind": "radius",
      "target": {"kind": "curve", "entity": 0, "member": 1},
      "value": {"type": "parameter", "name": "radius_mm"}
    },
    {
      "kind": "sweep",
      "target": {"kind": "curve", "entity": 0, "member": 1},
      "value": {"type": "parameter", "name": "sweep_deg"}
    }
  ]
}
```

The actual parameter value wire form must reuse ScalarIR.to_dict, not
this abbreviated illustration. Store literal/parameter expression
identity and its unit role; no SolidCraft names, generated IDs,
coordinates inferred from final BRep, or numeric replacement of a
symbolic expression. Radius and diameter are alternative size
dimensions on the same circular curve; reject duplicate/conflicting
driving size dimensions rather than silently demote one. Validate
line versus arc/circle eligibility, finite positive lengths, signed
angles, nonzero signed sweep strictly within a full turn for a
nonclosed arc, and owner/member availability before execution.
The initial angle/arc branch must retain semantic start/end roles
when sign or quadrant changes.

The remaining dimension families (point distances, ellipse half-axes,
arc length, measured/reference dimensions, tolerance/fit, downstream
read-only measured parameters) remain visible in the capability matrix;
do not claim parity until deliberately scoped and qualified.

## 4. Backend binding and solve order

The existing executor already tracks returned ordered boundary IDs,
semantic names within each boundary, construction curves and patterns.
Reuse those observed records. Resolve S147 references by exact entity
and original member. The current flattened optional named boundary
collection is for solid-edge selection and rejects duplicate names;
it is not a suitable global registry for independent same-named
sketch entities. Never derive an engine curve ID from an authored name
or a guessed sequential number.

1. Prevalidate relation intent, units and exact owner/member selection.
2. Draw existing coordinate-driven sources unchanged. Draw only the
   explicitly opted-in sources using finite seeds and controlled
   inference/connection behavior. Verify returned curve identities.
3. Bind dimensions to actual curve IDs. For later point relations,
   derive start/end/center roles only from the documented backend
   reference syntax and verify observed point alias/connectivity;
   preserve logical start/end across signed sweep changes.
4. Use the existing command and executor owners. A single explicit
   dimension may use `sketch.dimension` with `scale_sketch: false`
   and explicit kind; typed creators may be used where the exact
   behavior is equivalent. Inspect actual reply, not command success
   alone. The `sketch.draw.dimensioned` schema allows redundant sizes
   to become driven dimensions; require proof the authored value
   remains driving. Do not use `locate: true` indiscriminately before
   later independent relationships: it consumes all remaining freedom.
5. Apply only the declared/approved placement constraints, inspect
   solve status, degrees of freedom, driving kind and expression,
   exact curve identity and topology before finishing/extruding.
6. Verify saved parameter edits and reopen against independent
   measurements. Refuse invalid or ambiguous references; do not
   silently switch to a driven dimension or substitute fixed points.

Keep the unchanged legacy draw path exactly as is. Review whether
single-entity typed creators or explicit post-creation dimensions
best preserve the required connected geometry. The first runtime
probe must establish this rather than assume that all creators share
the same implicit inference. No new runtime or test framework.

## 5. Initial test-first corpus for S148

These are proposed independent expectations, not executed tests.
Use direct IR tests for eligibility/units, controlled backend replies
for exact command binding and a small set of real CAD witnesses.
Dimension rules should be common; do not add one implementation per
row or per consumer.

| Case | Input / action | Independent expected result |
| --- | --- | --- |
| D01 | Existing explicit-coordinate three-point arc | Byte-equivalent legacy sketch and command sequence; no extra dimensions. |
| D02 | Existing symbolic endpoint coordinate | Expression remains driving; no silent conversion to a numeric seed. |
| D03 | Opt-in source with symbolic seed value | Explicit refusal or separately reviewed coordinate dimension; never discard declaration. |
| D04 | Straight segment length 20→30 | Actual selected line length; independent sibling unchanged. |
| D05 | Line angle -45→135→270 degrees | Exact signed/quadrant heading, length 10 mm retained. |
| D06 | Circular arc R50, sweep 90 degrees | Radius 50, quarter-circle length 25π; actual driving constraints. |
| D07 | Same arc diameter 100 | Same radius; no independent radius dimension. |
| D08 | R50 and D100 together | Refuse duplicate driving size even when initially consistent. |
| D09 | Arc sweep -90→-270→90→270 | Signed arc branch; logical start identity retained. |
| D10 | Closed circle diameter 10→14 | Area 25π→49π; exact center stays fixed under declared placement. |
| D11 | Length dimension on arc or radius on line | Refuse incompatible reference/kind before execution. |
| D12 | Center reference as radius target | Refuse; dimension applies to circular curve, not center point. |
| D13 | Zero/negative/nonfinite/bool length | Refuse invalid scalar domain. |
| D14 | Zero/full-turn/nonfinite arc sweep | Refuse unsupported nonclosed-arc domain. |
| D15 | One parameter used as both radius and angle | Unit mismatch, not two implicit units. |
| D16 | Angle parameter expressed in degrees | Preserve declared unit and expression through parameter publication. |
| D17 | Two independent same-named curves | Controlled backend returns opaque IDs; bind only selected source/member. |
| D18 | Missing or duplicated curve reply / solver reports not solved | Refuse; no assumed IDs or fallback geometry. |
| D19 | Reported redundant / driven instead of requested driving dimension | Refuse the requested driving contract. |
| D20 | Saved radius and length edits and edited reopen | Actual geometry follows independent values, same driving relationships; compare fresh build where useful. |

For D06/D09, avoid assuming the geometry is fully constrained solely
because radius and sweep have values. Include explicit placement and
orientation policy in the real witness and inspect remaining DOF.
S149 will provide broader geometric relationships; S150 combines
them for the radius-defined connected crown profile. The Star Knob
shape remains only one library verification witness; its catalog
source and acceptance stay independent.

## 6. Bounded execution choice for S148

For the first dimension implementation, prefer the existing production-style
owner selection and explicit driving dimensions, with a single shared typed
IR. Keep public naming under the normal change-first review. The initial
runtime witness must not depend on S149's unimplemented general relation
API. Use minimal explicit anchoring already supported by the backend, with
separate seed/constraint phases and observed DOF, rather than a blanket
fixed-curve command. A line with start at the origin and independent driving
length L and angle A should have end (L cos A, L sin A). An arc with fixed
center and declared start direction, radius R and signed sweep S should
have end at center + R (cos(start+S), sin(start+S)); preserve the intended
major/minor branch. These are independent numerical test oracles, not
lowering formulas. A circle with fixed center and driving diameter D should
have area pi D^2 / 4 and extrusion volume pi D^2 h / 4. Require the actual
backend dimension expressions to remain driving and inspect edited/reopened
geometry. Use only authoring modes explicitly proven by those cases.

S148 does not need to implement all geometric constraints to qualify the
shared dimension types. If the required anchoring or signed sweep behavior
is not established, stop that specific case at the native witness and
record the gap; do not make a speculative public promise. S149 adds
relation kinds and S150 verifies a connected profile. The existing
coordinate-driven constructors and standalone extrusion API remain
unchanged until an explicit relation-preserving composition contract is
accepted.

The pinned DimensionResult schema provides an explicit response contract:
`param` (non-null for a driving dimension), `expression`, measured value,
`unit` (`mm` or `deg`), and `sketch.solved`/`dof`; `driven` is absent for
a driving dimension and true for a measurement. `redundant` indicates
a demotion. Validate the actual parameter identity, expression, expected
unit, finite measurement and solved state, then independently inspect
geometry. Do not require a top-level `constraint` ID on every 2D result:
the schema documents this optional field specifically for 3D dimensions;
observed `created` identities and inspection are the appropriate evidence
where needed. Omit `if_redundant: driven`, which explicitly permits the
unwanted fallback. Reject unknown neutral kinds rather than relying on the
engine's documented default-to-auto behavior for unknown type strings.
