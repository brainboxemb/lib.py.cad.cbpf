# Change 0061 — S36/S37 shared edge selection and solid modifiers

Status: maintainer requested implementation progress after accepting the
roadmap and reviewing example signatures on 2026-12-02. Concrete scope
below is the bounded candidate for those examples; do not extend to
unqualified selector families or advanced modifier modes.

## Minimal public contract

```python
from forge import Box, Edges, Faces

model = Box(80, 50, 15).fillet(3, edges=Edges.VERTICAL)
model = Box(80, 50, 15).chamfer(1, edges=Edges.from_faces(Faces.TOP))
```

Retain existing production Forge vocabulary rather than introduce new
ways to select the same edges. Fillet takes a radius in mm, chamfer an
equal setback distance in mm. Both accept Scalar (literal, parameter,
expression) and the same Edges selector. Preserve existing
Edges.VERTICAL default for compatibility. Vertical refers to straight
edges parallel to owner Z, not global gravity or original primitive
indices. Select from actual native geometry. Face-boundary selection
resolves a unique actual cardinal planar face of the receiver (same
semantics as S24), then selects its observed boundary edges, including
inner hole rims. Repeated faces must fail explicitly; do not select a
different face based on enumeration order.

For one specific circular hole rim, use an explicit fixed XYZ edge pick
point in the owner frame, as production Forge already supports:

```python
plate = Box(80, 50, 15) - Cylinder(d=12, h=30)
model = plate.chamfer(1, edges=[(6, 0, 7.5)])
```

Point picks are fixed owner coordinates, not arbitrary topology IDs.
Use native body-qualified picks and preserve kernel errors. No persistent
edge-index public API. Resolve indices freshly from native results for
the semantic selectors. Native exact-fit constant fillet and exact
selected edges (tangent_chain=False) are the initial mode. Do not silently
reduce an excessive radius. Chamfer uses the same edge resolution; native
unequal distance, angle, flip and tangent chains remain separately
reviewed extensions. Existing production uses tangent chaining by default;
explicit exact-edge initial mode is a deliberate DEV boundary.

## Layering

- Neutral selector value and typed edge modifier intent, with source
  shape and scalar. Frontend and IR remain free of native IDs.
- Backend plan binds live receiver; query model.edges/model.faces,
  resolve selected native indices, validate owner and cardinality, pass
  body-qualified refs to solid.fillet/solid.chamfer. No synthetic fillets,
  assumed primitive edge order or geometry repair.
- Vertical edges: observed endpoints and length must establish a straight
  owner-Z segment. Face boundary: use native observed adjacency names
  where exact and verified; fail rather than assume coplanarity equals
  membership on complex bodies. Qualify initial simple planar plates
  before claiming general composite selection. Explicit point picks
  delegated to native kernel.
- Result must retain exactly one live body and native feature identity.
  Support further native modeling on the result only where qualified.
  Named fillet/chamfer feature references can be added when S35's feature
  contract is extended, not as implicit new behavior.

## Tests and examples

Probe #169 tests vertical edges, top face edges and circular rims on
boxes/drilled plates, editable radius/distance, save/reopen and refusal
of oversized fillet. Add source dimension edits, native topology evidence,
fixed-point rejection and explicit equal-distance volume checks.
Use a shared selector test module for S36/S37; qualify each step
separately after accepted predecessor. Include rendered examples with
before/after selection explanation in API docs. S36 does not implement
chamfer prematurely; S37 adds one modifier over the shared contract.

Production reference: 538faa7e999b5b40c111d1a7c105bbceb15c7ce5.
REQ-002/005/008/012/013/014/021/024/027. S38/S39 remain postponed.
