# Step0022 — Native Shape rotation

Approved change 0046 (#120), 2026-12-01. Based on S21 dev 3886798a,
candidate full qualification 46676096356 passed. Rotation about the
authored origin uses ordered owner-axis X/Y/Z degrees. Retain the source
IR and lower to a single native solid.move rigid matrix, with observed
body identity and feature ID. Shared numerical rotation math is reused
by occurrence Pose without sharing their different placement semantics.

Production comparison at pinned 538faa7e999b5b40c111d1a7c105bbceb15c7ce5:
old Shape.transform(axis=..., angle=..., origin=..., translate=...)
creates native history, default pivot (0,0,0). New rotate is an extension
with a different pivot/default and XYZ convenience API, not a compatible
replacement. Explicit pivot, axis-angle and combined transform feature
remain deferred. No prior DEV API or production code changed.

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



Native copy + rotation, nested owner rotation and save/reopen tests are
included. Each new public method is bound to the documentation contract,
independently authored IR/command fixtures, and observed native evidence.
The earlier S21 permanent qualification 46677411978 passed.

Maintainer approved equivalent principal Axis/angle and keyword-only XYZ
call forms. Both normalize in the frontend to the same neutral IR and
native matrix plan. Documentation validates both typed overloads and the
actual implementation signature; executable examples cover both. Prior
candidate run 46678186175 passed geometric rotation and matrix checks;
nested save/reopen comparison had inconsistent sorting, now corrected.
