# Change 0061 — S36/S37 shared edge selection and solid modifiers

Status: maintainer approved the consumer-driven extension on 2026-12-02.
The original minimal contract below is the first qualification slice, not
the target API. Implement in bounded slices; no unqualified support claims.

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

## Consumer-driven selector extension (approved 2026-12-02)

The public contract is authored from model use cases; the IR remains the
single backend-independent intent. Native topology inspection, name parsing,
edge identity binding, tolerances and geometric filtering are entirely
internal to each backend. Never write observed native IDs back into IR.
No general Forge kernel or separate resolver layer.

| Selector | Intent |
| --- | --- |
| `Edges.VERTICAL` | All straight non-seam edges parallel to owner Z, including edges adjacent to curved faces where valid |
| `Edges.HORIZONTAL` | All non-seam edges contained in an owner-XY-parallel plane, including circular rims and planar arcs |
| `Edges.ALL` | All genuine non-seam edges of the body; kernel decides modifier feasibility |
| `Edges.parallel(Axis.X/Y/Z)` or `Edges.parallel(Vector(...))` | All straight non-seam edges parallel to the specified nonzero direction (either sign) |
| `FRONT + LEFT` and other orthogonal cardinal pairs | Shared boundary of the two indicated actual faces, distinct from union of boundaries via from_faces |
| `Edges.from_profile(*segment_names, sides="both")` | Boundaries of an extrusion originating from the named sketch segments, including established wildcard use |
| `Edges.from_vertices(*vertex_names)` | Extrusion-direction edges originating from named sketch vertices |
| `Edges.from_faces(*faces)` | Union of the boundaries of selected faces, including inner rims |
| XYZ picks | Explicit native fallback, not a substitute for parameter-stable semantic selection |

Use the existing Anchor composition vocabulary rather than a second
cardinal selector type; expose the six cardinal constants for the model
syntax. Reject opposite/same-axis pairs and three-axis vertex selectors
as edge requests. All twelve orthogonal pairs must be qualified. Owner
coordinates, not original primitive axes; qualify rotated bodies and
transformed sketches. Multiple matching cardinal faces or ambiguous
history require explicit diagnostic until disambiguation is designed.

Horizontal is not merely X/Y-parallel. Endpoints of a curved edge alone
cannot prove planarity. Establish exact native evidence (e.g. planar face
adjacency, native curve type/plane); investigate other planar curves
before generalizing. Do not silently drop unsupported curve classes or
invent a geometric approximation. Native seam identification must be
qualified; the initial two-planar-faces vertical filter is not a general
contract. Native topology names are observed, never predicted.

### Consumer qualification matrix

Production pin 538faa7e999b5b40c111d1a7c105bbceb15c7ce5 and catalog
brainboxemb/2026-011-02.cad.solidcraft are references, not implementation
dependencies. Existing consumers: basic/plate, basic/sample_plate,
components/simple_mft, basic/plastic_enclosure_pi (vertical);
basic/wall_hook (vertices and FRONT/BACK boundaries);
components/corner_bracket (named vertex then wildcard named segments);
subassemblies/benchdog_clamp (named vertices);
production asymmetric-chamfer (named profile and distance2/flip).

Qualification order:
1. S36 baseline and shared selector evidence: all cardinal pairs, vertical,
   horizontal, parallel, all, holes, seams, moved/rotated body. Test actual
   selected edge identities/geometry as well as result volume. Fail closed
   on ambiguity or insufficient native information.
2. S37 chamfer using exactly the same selector intent and backend resolver.
   Include equal distance, then production two-distance and flip proof.
3. Named profile/vertex provenance slice with direct and sketch extrudes,
   wildcard selection, sequential fillet/chamfer, upstream dimensions,
   save/reopen and native parameter edits. Use native curve/feature
   identities if supported; otherwise bounded backend point binding with
   explicit limitations. Do not claim general persistent topology naming.
4. Permanent consumer-derived models, particularly Wall Hook and Corner
   Bracket. Preserve the accepted step snapshots. Pattern alignment
   correction tracked independently in #173.

Exact constant fillet and no implicit tangent chain remain the initial
qualification boundary. Review tangent chaining using real consumers
before changing defaults. No premature Shell/Sweep extensions.
