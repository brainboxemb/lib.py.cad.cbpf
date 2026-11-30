# Step0010 design log — On and Align

Status: candidate. [Change 0029](../docs/changes/0029-on-and-align.md), #61.
Base: S9 dev 1b774c82, permanent qualification 46495124522.

## Decisions

- User approved on and align as one surface-relative placement slice.
  No separate public Placement abstraction; revisit with assemblies.
- On uses the child's local bottom, target cardinal datum and local XY
  offsets. AttachmentIR retains surface_offset (including zero offsets);
  ordinary attach omits it. The same rigid frame mapping is reused.
- AlignmentIR preserves both owner snapshots and projects the reference
  difference onto the target normal. No rotation or implicit Boolean.
- Existing native primitive translation is reused; no Engine, transport,
  or additional CAD runtime dependency. Align can use a target as a
  construction reference without creating it.
- Independent fixtures cover on_top, on_side, on_center and align_top.
  Actual face selection is a separate topology-dependent requirement.

## Temporary limitations carried forward

| ID | Limitation | Review trigger |
| --- | --- | --- |
| S6-L01 | Single surviving native body | #44 before independent objects and Components |
| S6-L03 | Primitive placement resolved before native history | Native feature reference proof |
| S7-L01 | No general rotate or AxisLine API | Transform/pattern use case |
| S8-L01 | Explicit composite bounds anchors deferred | Result bounds/topology |
| S8-L02 | No parameter or persistent native dependency | Parametric proof |
| S9-L01 | Primitive datums only; no custom handles, oriented corners/edges or attach offsets | Mounting use cases |
| S9-L02 | Box rotation Cartesian only; repeated relative placement as child deferred | Rigid transform proof |
| S9-L03 | Immutable snapshot references, not topology handles | REQ-012/013 |
| S10-L01 | On and align use cardinal construction datums; curved datums may be virtual | Actual topology queries |
| S10-L02 | Align requires parallel or antiparallel normals; no axis mask | Alignment use case |

## Compatibility

Production Forge on uses target shape, face and offset tuple. DEV uses
an object-owned reference and local x/y keywords. No production assembly
alignment equivalence claimed. No separate public Placement type added.
Previous snapshots remain frozen. Candidate qualification pending.
