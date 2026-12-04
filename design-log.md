# Step0025 — Sketch support and explicit extrusion Boolean

Approved change 0049 (#121), based on S24 dev 69cfbee7. Existing
child-first attach/on/align and Shape Boolean operators remain unchanged.
Sketch accepts Plane, Reference or Face. Datum frames are authored
construction references; native face support is bound from actual
model.faces evidence and must report exact_face. Native sketch axes
are verified against observed face plane, not guessed pick position.
For same-source join/cut, one native extrusion with explicit target
replaces an unnecessary cutter body. Through-all uses a deferred
ExtrudeIR with no finite distance; only subtraction from its exact
source is valid. Native direction into material is derived from the
actual sketch normal and outward face normal. No height(), Depth,
cut() or automatic modification.

Production comparison pinned 538faa7e999b5b40c111d1a7c105bbceb15c7ce5:
old Sketch(on=shape,parent=Anchor.TOP) and Depth.THROUGH_ALL imply
a cut on the attached shape. DEV uses explicit - and through_all=True
with an actual Face or independent datum. This is a deliberate new
public contract, not production signature compatibility.

S25-L01: Native face finite extrusion is currently qualified only
as a same-source join/cut; independent new body from a native support,
cross-body, cross-group and shifted tool dependencies remain deferred.
Explicit standalone face sketch retains its support body.
S25-L02: Datum sketches have no claimed persistent native topology
link; general mixed planar/solid roots and composite datums deferred.
S25-L03: No profile selection/patterns, parameter/property queries
or arbitrary normals. #103 and later parameter review.
S24-L01: no curved/noncardinal or explicit point/area selectors.
S21-L01 (#122): copy across execution groups or nonzero inherited parent
offsets remains unsupported. No synthetic source rebuild.

Qualification pending: independent IR, scripted observed body/face/sketch
identities, native geometry, exact support, save/reopen and upstream edit.

## Carried limitations

| ID | Limitation | Trigger |
| --- | --- | --- |
| S6-L01 | Native empty intersection rejected by SolidCraft; downstream multi-body/empty operations unsupported | #44 before broader Boolean support |
| S6-L03 | Primitive placement resolved before native history | Feature reference proof |
| S7-L01 | No general rotate or AxisLine | Transform/pattern use case |
| S8-L01 | Composite bounds anchors deferred | Result bounds/topology |
| S8-L02 | No parameter or persistent native dependency | Parametric proof |
| S9-L01 | Primitive datums; no custom handles/corners/edges | Mounting use cases |
| S9-L02 | Cartesian box rotation; repeated relative placement deferred | Rigid transform proof |
| S9-L03 | Immutable snapshot references, not topology handles | REQ-012/013 |
| S10-L01 | On and align use cardinal construction datums | Actual topology queries |
| S10-L02 | Align requires parallel normals; no axis mask | Alignment use case |
| S11-L01 | Standalone named planes; no attached sketch | Attached sketch proof |
| S11-L02 | Rectangle/circle only; general overlapping planar material regions deferred | S12 review |
| S11-L03 | No user constraints, profile chains or associative patterns | Dedicated proof |
| S11-L04 | Curve IDs checked during execution, not yet exposed as reusable feature bindings | Profile/feature pattern proof |



