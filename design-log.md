# Step0021 — Independent body copy and naming

Approved public direction in change 0045 (#114). Based on accepted S20, dev 2c347a7e, permanent qualification run
46663310194.
Keep authored labels separate from native observed body identities.
A copy is a distinct body, not a component occurrence or a synthetic rebuild.
The initial frontend retains the exact source IR object as a dependency.
Native command schema confirms solid.move(copy=true, body_name=...)
and body.rename(body=..., name=...). Rename returns body/name rather
than the normal feature result lists; handle separately. SolidCraft
requires the new name to be unused by any other body, so do not assume
owner-local uniqueness is sufficient. Native collision policy and
copy-before-consumption scheduling still need qualification.

Production revision 538faa7e999b5b40c111d1a7c105bbceb15c7ce5 is the
comparison baseline. Production frontend Shape and primitive implementations
lack the independent body copy/rename/name contract introduced here. S21
extends the new DEV API without changing existing unnamed calls or linked
occurrence behavior. Existing production-only operations and compatibility
work remain deferred; no production API is changed. This branch is
not an accepted snapshot. No production Forge modifications.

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


Native copy plan schedules copies once at the exact source identity before
later consuming operations. No structural-equality caching. Selected copy
without retained source uses native removal. Nonzero inherited parent
translation on tracked copy sources is rejected until separately proven.
Native identity and command-count tests are part of the acceptance gate.

Candidate run 46663924860 passed 253 unit, 43 integration, 66 native and
documentation tests; static failed only formatting and tuple type inference.
Run 46672602375 passed all five layers after correction. Native edge-case
coverage extended for unnamed copy, named extrude, mirror, same-name rename,
nested union and later source mutation. New qualification required.

Run 46673575110 exposed a native naming constraint: a removed source
body's old name remains reserved by its Remove feature. Named reflection
now renames the source before mirroring and requests the authored name
on the native result. Unnamed mirror commands remain unchanged. The
new native mirror test must pass before acceptance.

S21-L01 (#122): copy dependencies spanning separate solid groups around
component/placement actions are rejected in preflight, rather than silently
rebuilding a source. Ordinary copies in one component's contiguous solid
group are supported. Resolve ordered owner execution before expanding this
boundary; do not reorder native history as a shortcut.
