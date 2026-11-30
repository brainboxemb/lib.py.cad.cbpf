# Step0008 design log — Primitive origins and absolute placement

Status: candidate. [Change 0026](../docs/changes/0026-primitive-origin-and-placement.md), #52.

## Decisions

- All 27 oriented bounds datums have names. CENTER is neutral and the default.
  Duplicate or conflicting selector axes are model-definition errors.
- ShapeIR retains the constructor datum and its world position. Center
  resolution is backend-neutral, analytic and uses literal dimensions.
- at() positions the local origin absolutely; move() translates relatively.
  A primitive can select another explicit datum without redefining its origin.
  The result of every Boolean inherits the authored left operand's local
  origin, independently of native target selection. Composite at computes
  a displacement from that origin and uses BodyMoveIR.
- Primitive move sets initial placement. Composite move preserves an ordered
  BodyMoveIR and lowers to solid.move after the source history. The target
  is bound from the preceding observed native result, never predicted.
  Repeated nonzero body moves are distinct history operations. Zero moves
  are no-ops; subsequent cuts or combines use the moved result.
- attach describes a dependency; Boolean operators determine how to use
  positioned geometry. Attach and align are separate future proofs.

User confirmed the constructor-origin default on 2026-11-30; the legacy
CENTER default is deliberately not retained.

## Approved follow-up: move history (2026-11-30)

The user approved extending S8 itself rather than a separate step. Production
Forge main e9ed359ca5721873094f18cb392045ade419d4c1 uses move() to distribute
CSG offsets through primitive positions; transform(translate=...) is a separate
SolidTransformIR lowered to solid.move. S8 retains one move() API and changes
the history of composite moves, not the geometric result. Primitive moves
remain initial placement. No transform() alias or rotation is added.
The S7 moved_join model remains frozen; S8 has an explicit native move and
retains the same final geometry. Tests also cover a move before and after a
cut, repeated moves and a moved composite tool. Native proof is required.

## Approved follow-up: composite origin (2026-11-30)

The user approved inheriting the authored left operand's origin for every
Boolean, including a + (b + c) where the native target comes from b.
A move translates that origin; at places it absolutely. No native bounding
box query or native name is needed to determine the origin. Local axes
remain world-aligned in S8; rotation is deferred. Explicit composite
anchors (including CENTER) are deliberately rejected until result bounds
semantics are reviewed. No-op at generates no move.
The independent absolute_composite fixture distinguishes the left origin
from the native target and verifies the native move delta and final bounds.

## Temporary limitations

| ID | Limitation | Review trigger |
| --- | --- | --- |
| S6-L01 | Single surviving native body and preserved target identity | [#44](https://github.com/brainboxemb/lib.py.cad.forge.DEV/issues/44), before independent objects and Components |
| S6-L03 | Primitive placement is geometric; composite move now authors history | Attachment, face and history proofs |
| S7-L01 | No angle constructors, rotation, AxisLine or topology-selected axes | Concrete transform, revolve or pattern use case |
| S8-L01 | Explicit composite anchors deferred; combined curved anchors are bounds datums, not surface points | Result bounds and topology review |
| S8-L02 | No attach, align, parameters or native dependencies | Separate approved design steps |

## Compatibility with production Forge

Pinned source: brainboxemb/lib.py.solidcraft.forge main at
b115b13ae7164dcbda48ee6910bd019b5c330fa3, frontend/primitives.py,
frontend/selectors.py, frontend/shape.py and frontend/placement.py.

| Contract | S8 comparison |
| --- | --- |
| Default centered Box/Cylinder/Sphere, principal axes, primitive move and Boolean operators | Preserved |
| Constructor anchors, cardinal and named corner values, UP/DOWN aliases, lower-case value strings | Preserved |
| All 12 named edge anchors, arbitrary vector cylinder direction | Extended |
| Composite anchor selector addition | Same intent; returns Anchor rather than old private selector |
| move() after Boolean | Same final geometry, deliberately different native history; no separate transform needed |
| transform(translate=...) | Translation use case covered by move(); no separate API in S8 |
| at(x,y,z,anchor=...) on primitives | Preserved explicit datum placement |
| at() default after noncenter constructor | Deliberate difference: constructor datum, not CENTER. Explicit Anchor.CENTER reproduces old placement |
| at() on Boolean result | Extended: inherited left origin, native move history |
| at(target) and child= | Deferred/replaced by separate relational API; source incompatibility |
| INNER_BOTTOM, attach, on, assembly relationships | Deferred; topology/ownership not proven |
| Box(thickness=...) | Existing incompatibility (DEV uses height); not introduced in S8 |
| AxisLine, patterns, revolve, rotation | Deferred |

Production is untouched. No full source compatibility claim. Earlier snapshots
remain frozen. Native qualification pending.
