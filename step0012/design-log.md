# Step0011 design log — Sketch

Status: candidate. Change 0030, #64, approved 2026-11-30.
Base S10 dev 03dae5f5; permanent run 46505816904 passed.

## Decisions

- A standalone sketch is a valid model result independently of a solid.
- Sketch is a scoped authoring context; 2D entity handles modify only
  their active owner; frozen SketchIR holds immutable ordered entities.
- Plane XY/XZ/YZ matches the SolidCraft named right-handed frames.
- Native rectangle/circle commands are separate from sketch creation and
  finish. Execution retains the observed sketch identity; curve
  identities are checked without predicting them.
- API metadata uses peer categories Primitives 2D, Primitives 3D,
  Sketch, Geometry, Transformations and Booleans. Historic snapshots
  remain unchanged. Shared validator recognizes separate method owners
  and checks declared return types.
- Native verification uses read-only sketch inspection, document history
  and a fresh session reopen. No body-volume proxy for sketch geometry.
  Native qualification pending.

## Translator refinement

ShapeTranslator owns Boolean traversal and body result dependencies;
SketchTranslator owns ordered create/entity/finish commands. Each
primitive has one typed specialized translator selected by an explicit
instance-local map. Command.bind owns native body binding, sketch entity
commands own expected curve counts. The backend chooses the execution
path without a pass-through root translator. No global registry,
frontend/backend dependency or public API change.

## Independent planar values

Outside an explicit sketch, 2D primitives are independent values; move
returns a new value. The active sketch continues to collect mutable
entity handles and freezes the successful result. Boolean operators
preserve planar material intent in Boolean2DIR, not a contour list.
Mixed-dimensional operands are invalid. Boolean expressions are
authored outside an active Sketch; native material realization and
extrude are S12. A planar expression is loadable for IR inspection;
attempting native execution reports an explicit unsupported operation.
No coordinate-based public selection is added.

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
| S11-L02 | Rectangle/circle only, no region selector or extrusion | S12 review |
| S11-L03 | No user constraints, profile chains or associative patterns | Dedicated proof |
| S11-L04 | Curve IDs checked during execution, not yet exposed as reusable feature bindings | Profile/feature pattern proof |

## Production comparison

The with Sketch syntax is familiar, but the standalone result is a
first-class model root. Scoped mutable entity handles differ from
immutable 3D Shape transformations. No production API compatibility
claim. Production issues #61, #267, #282, #561, #678 and #698 guide
future region/feature identity, constraints and pattern proofs.
