# Step0008 design log — Primitive origins and absolute placement

Status: candidate. [Change 0026](../docs/changes/0026-primitive-origin-and-placement.md), #52.

## Decisions

- All 27 oriented bounds datums have names. CENTER is neutral and the default.
  Duplicate or conflicting selector axes are model-definition errors.
- ShapeIR retains the constructor datum and its world position. Center
  resolution is backend-neutral, analytic and uses literal dimensions.
- at() replaces position, move() accumulates. The accepted default of at()
  is the constructor datum; explicit anchor selects another datum for this
  placement without redefining local origin.
- attach describes a dependency; Boolean operators determine how to use
  positioned geometry. Attach and align are separate future proofs.

User confirmed the constructor-origin default on 2026-11-30; the legacy
CENTER default is deliberately not retained.

## Temporary limitations

| ID | Limitation | Review trigger |
| --- | --- | --- |
| S6-L01 | Single surviving native body and preserved target identity | [#44](https://github.com/brainboxemb/lib.py.cad.forge.DEV/issues/44), before independent objects and Components |
| S6-L03 | Placement is geometric, not an authored history feature | Attachment, face and history proofs |
| S7-L01 | No angle constructors, rotation, AxisLine or topology-selected axes | Concrete transform, revolve or pattern use case |
| S8-L01 | Composite at and composite anchors not defined; combined curved anchors are bounds datums, not surface points | Composite origin and topology review |
| S8-L02 | No attach, align, parameters or native dependencies | Separate approved design steps |

## Compatibility with production Forge

Pinned source: brainboxemb/lib.py.solidcraft.forge main at
b115b13ae7164dcbda48ee6910bd019b5c330fa3, frontend/primitives.py,
frontend/selectors.py, frontend/shape.py and frontend/placement.py.

| Contract | S8 comparison |
| --- | --- |
| Default centered Box/Cylinder/Sphere, principal axes, move and Boolean operators | Preserved |
| Constructor anchors, cardinal and named corner values, UP/DOWN aliases, lower-case value strings | Preserved |
| All 12 named edge anchors, arbitrary vector cylinder direction | Extended |
| Composite anchor selector addition | Same intent; returns Anchor rather than old private selector |
| at(x,y,z,anchor=...) on primitives | Preserved explicit datum placement |
| at() default after noncenter constructor | Deliberate difference: constructor datum, not CENTER. Explicit Anchor.CENTER reproduces old placement |
| at(target) and child= | Deferred/replaced by separate relational API; source incompatibility |
| INNER_BOTTOM, attach, on, assembly relationships | Deferred; topology/ownership not proven |
| Box(thickness=...) | Existing incompatibility (DEV uses height); not introduced in S8 |
| AxisLine, patterns, revolve, rotation | Deferred |

Production is untouched. No full source compatibility claim. Earlier snapshots
remain frozen. Native qualification pending.
