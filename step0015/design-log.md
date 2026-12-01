# Step0015 design log — Component context

Status: candidate, approved change 0037 (#84). S14 remains frozen.
The public context owns independent solid roots; ComponentIR represents a
definition with one implicit initial occurrence. Backend validates observed
native identities, restores root scope, and uses the existing solid planner.
Production comparison: pinned 538faa7e999b5b40c111d1a7c105bbceb15c7ce5.
Component context extends the experiment; production decorator parity, copy,
placement, grounding, nesting and cross-owner references remain deferred.
Candidate 173e4a3d passed all five gates in run 46634658132 (40 static/tool,\n194 unit, 26 integration, 54 native, 1 docs). Observed one component with\ntwo independent bodies plus a separate root solid, identity occurrence,\nand save/reopen. The native document root name follows the saved filename;\nall child ownership, identity and geometry survived unchanged. The final\nacceptance adds sibling component/local cut and extrusion proof and\nmalformed native component identity tests. No kernel changes.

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

