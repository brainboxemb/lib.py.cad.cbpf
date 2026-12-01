# Step0016 design log — Component decorator

Approved change 0039 (#90). S15 is frozen and permanently qualified
(46636144138). The decorator is a frontend-only adapter to the existing
Component context. No IR, engine, backend or connector changes.
Production comparison: pinned 538faa7e999b5b40c111d1a7c105bbceb15c7ce5.
Preserve @component and explicit single Shape return. Returning None
supports independent roots. Ordinary Python constructors are used;
production parameter reflection, include=, definition caching and
occurrence reuse are deliberately deferred. This is not full API parity.
The shared docs validator gains an opt-in decorator contract (old
snapshots retain their existing contract). Evidence identity matching is
corrected in S16 copies of component tests.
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

