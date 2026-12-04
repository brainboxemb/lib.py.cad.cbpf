# Step0012 design log — Extrude

Status: implementation candidate; change 0031, #67.
Base: S11 dev 41687293, full qualification 46519650317 passed.

## Decisions

- Extrusion is a solid Shape geometry node with the original planar source.
- Signed scalar, explicit symmetric direction and independent bounds are
  distinct authoring intent. No public point-pick selector.
- First native slice targets standalone extrusion, explicit Sketch and
  strictly contained planar difference. Further planar material selection
  and ordered solid composition require separate native proof in this step.
- Direction enum is documented and validated like other geometry types.
- No changes to historical steps or production Forge.

## Carried limitations

| ID | Limitation | Trigger |
| --- | --- | --- |
| S6-L01 | Single surviving native body for solid roots | #44 before independent objects and Components |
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

## Production comparison

The with Sketch syntax is familiar, but the standalone result is a
first-class model root. Scoped mutable entity handles differ from
immutable 3D Shape transformations. No production API compatibility
claim. Production issues #61, #267, #282, #561, #678 and #698 guide
future region/feature identity, constraints and pattern proofs.
