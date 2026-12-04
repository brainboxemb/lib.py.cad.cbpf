# Step0024 — Native planar face selection

Approved [change 0048](../docs/changes/0048-shape-face-selection.md)
(#121), based on S23 dev 68b55f9b. The six old Forge Faces values are
unchanged; actual unique planar owner-local normal matching replaces
the production largest-face policy. Face carries an exact authored
ShapeIR snapshot and selector; native index/point/history are session
evidence. Neither authoring nor selection consumes source roots.
No Component/Occurrence face API. No new public runtime query engine.

Native model.faces response validates body identity, unique index,
unit planar normal and real pick point. Sphere/no-match, stepped box
ambiguity, moved/rotated/Boolean geometry have separate native proofs.
S25 will consume this binding in a sketch; no claims about attachment
persistence or cross-owner placement yet.

Production comparison pinned 538faa7e999b5b40c111d1a7c105bbceb15c7ce5:
old frontend/selectors.py exports the same six Faces values and native
lowering chooses largest matching planar face. DEV deliberately rejects
ambiguity and exposes a separate Shape-owned neutral reference.

S24-L01: no curved/noncardinal or explicit point/area selectors, no
cross-occurrence binding; revisit with topology feature use cases.
S24-L02: native selection tested independently, not yet consumed by
model execution. S25 adds attachment and explicit Boolean extrusion.
S22-L01: construction datums on composite/rotated bodies remain deferred.
S21-L01 (#122): copy across execution groups or nonzero inherited parent
offsets remains unsupported. No synthetic source rebuild.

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



