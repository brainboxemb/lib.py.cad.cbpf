# Step0017 design log — Linked component copy

Approved change 0040 (#93). S16 permanent qualification 46638412473
passed; S1–S16 remain frozen. Copy creates a separate occurrence
of the same definition and inherits the source occurrence pose.
No geometry rebuild or deep copy. The ordered model-local source
reference is serialized by root index, never by native ID or name.
Production comparison: 538faa7e999b5b40c111d1a7c105bbceb15c7ce5.
Preserve linked copy and inherited pose; name and placement arguments
are deferred. Rotation and independent absolute/relative placement are
S18; locking S19; nested components S20; mirroring separately reviewed.
Candidate qualification pending.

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

