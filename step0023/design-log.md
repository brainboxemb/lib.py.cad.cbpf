# Step0023 — Unified rotation call forms

Approved change 0047 (#129), based on S22 dev 36d1f64d. Shared frontend
argument normalization; body rotation and placement lowering remain
independent and unchanged. Component and Occurrence now accept Axis/angle
or keyword-only XYZ; numeric positional XYZ is deliberately removed from
these DEV receivers. Shape behavior and old snapshots remain unchanged.
Placement keeps its origin, parent axes, same-handle behavior, definition
identity and ordered native history. No backend changes.

Production comparison at pinned 538faa7e999b5b40c111d1a7c105bbceb15c7ce5:
S22 documented production Shape.transform as a distinct explicit-pivot
contract. This change only aligns DEV call syntax; it does not claim
production Component/Occurrence signature compatibility. Production
frontend/model_components.py defines absolute Placement(rotation=(axis,
degrees)), including arbitrary nonzero vectors, and ModelInstance.copy
with placement=. It has no imperative ModelInstance.rotate method.
S23 preserves S18's experimental imperative semantics; principal-axis
convenience is an extension, not full production placement parity.
Arbitrary vector axes, absolute placement parity and expressions remain
deferred.

Qualification: existing occurrence-placement example uses both Axis forms
and the unchanged independent IR/connector fixtures; native regression
and parameterized unit tests prove the same placement semantics. All gates
pending.

S22-L01: general topology/cardinal reference and attach on a rotated
body are deferred; do not flatten rotated history into a new primitive.
The authored origin remains available in IR for at/move/rotate.
S21-L01 (#122): copy across execution groups or nonzero inherited parent
offsets remains explicitly unsupported. No synthetic source rebuild.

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



