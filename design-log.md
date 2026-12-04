# Step0020 — Native Shape mirroring

Change 0043 (#105), approved for implementation 2026-12-01. S19 permanent
dev qualification 46653880157 passed. Body reflection is distinct from
rigid occurrence placement. Shape.mirror(Plane) returns a single new
immutable intent, replacing the source among implicit roots. Native
mirror followed by remove retains source history. No geometry emulation.

Production revision 538faa7e999b5b40c111d1a7c105bbceb15c7ce5 has no
Shape.mirror; this is an extension, not a breaking change to existing
Shape transforms. Production sketch mirroring is not implemented here.
MitCAD 0.77.0 has native body mirror, not qualified here. Nested ownership
and semantic occurrence labels carry forward unchanged. Explicit retained
source/copy, feature mirror, custom planes and topology are deferred.
Native qualification, including local plane semantics and handedness,
remains pending.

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


First candidate run 46660234557: 61 native tests passed, including
asymmetric hole reflection and downstream no-op hole probe. Static format,
empty owner in cross-component test and missing concept mapping failed;
corrected in the next candidate. Additional native owner, XY/XZ and
move/save/reopen coverage added; qualification pending.
