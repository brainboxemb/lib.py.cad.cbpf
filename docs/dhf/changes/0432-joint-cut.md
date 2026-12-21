# Change 0432 — Multi-body material operations (S163)

Refs #947/#948, #1031, #1030, #1032, #1033. Maintainer approval
2026-12-14 12:53 UTC: implement the bounded public joint cut as S163,
after S162. S162 permanent primary 49293564272 and exact archive
024337266d0959adf2b191302dfd76fc8247b95e are verified. Accepted DEV
source 43966f1ffb4712064ae368359dcaafc52b9f5fa7; completion review
#1037 at 25bd21ff2f050168e3eb384bbd6af17e344802b8.

## Intent and public contract

Add `cut(*, targets: tuple[Shape, ...], tool: Shape) -> Shape`.
Select two or more distinct current shapes and one separate tool
with exclusive authored material dependencies in the same owner.
The result is the complete remaining material, not one privileged
receiver; selected operands are consumed atomically. Unselected
intersecting bodies remain unchanged.

```python
from cbpf import Anchor, Box, Rectangle2D, Sketch, cut

a = Box(5, 5, 10, anchor=Anchor.BOTTOM).move(x=-10)
b = Box(5, 5, 10, anchor=Anchor.BOTTOM).move(x=10)

with Sketch("Cutters") as sketch:
    Rectangle2D(30, 7)

model = cut(targets=(a, b), tool=sketch.extrude(2))
```

This leaves two separate 200 mm³ closed solids. Use a common owner
and implicit model collection when other independent shapes must
also be retained. The result is terminal, even when saved parameter
changes leave only one or no bodies. Material may be restored by
valid later saved parameter edits. No single-body datum, subsequent
geometry, naming, configuration or presentation is promised.

## Design and compatibility

Use existing Shape authoring, scope and atomic root registration,
backend-neutral JointCutIR and exact dependency checks. Reuse the
single BodyExecution result ledger, ordinary extrusion binding,
existing planner, executor and ownership validation. The SolidCraft
adapter emits one finite cut with an explicit ordered target list,
not a temporary tool body or a Combine sequence. Validate current
and completed material inventories, every owner including empty
definitions, allowed retained/removed/created effects and separate
historical feature identity.

First measured scope: stable independent Box and positive Z-axis
Cylinder histories, supported relative moves, no material/appearance
or feature metadata; a separate unnamed, untransformed positive
finite single-sided XY sketch extrusion starting at zero, rectangle
and circle entities with ordinary default profile selection (including
nested loops). No sketch dimensions, origin/offset/rotation, patterns,
projection, taper, through-all or explicit regions. Root and
unannotated component-local definitions, including linked and
nested placements. Other targets, arbitrary result sets, persistent
individual member selection, cross-owner participation and downstream
scalar operations remain deferred. MitCAD refuses the neutral operation
explicitly.

Pinned production Forge SCPF 0baee90cba948910821673293c2c58b8c58673f5
uses a single target and tool for binary subtraction (Shape.__sub__,
BooleanShape and BooleanIR); the new joint operation is a CBPF
extension. Existing binary subtraction and all previous public
signatures and behavior remain unchanged. No production modification,
new dependency, framework, second result registry, or consumer
migration.

## Ordered work and acceptance

1. Preserve all earlier research and measured controls. Reconcile
   the existing #1031 candidate with the exact accepted S162 and
   its Markdown-only closeout, without changing production logic.
2. Keep the approved public binding, API example and expected
   neutral IR, functional/backend specifications, and specific
   verification criteria. Explicitly connect the existing independent
   backend refusal, linked neutral ownership and external consumed
   reference controls. No geometry assertion is weakened.
3. Review the existing source and direct neutral controls: invalid
   selection, rollback, exact identity and exclusivity, terminal use,
   unsupported target/tool histories, plan and effects, root/component
   ownership, source equivalence and independent backend refusal.
4. Retain all measured geometry and replay cases: mixed stable
   primitives, more than two participants, initial miss, splitting,
   empty/restored selected material, unchanged witness, nested sketch
   loops, linked/nested owner identities, feature identity, actual
   public example and save/reopen. The example verifies both exact
   200 mm³ bodies, bounds and absence of an independent cutter.
5. Update ci.yml to step0163, preserve runtime and full layer
   selection, restore inherited build request. Exact current-tree
   Ready acceptance, owner merge, permanent primary and immutable
   snapshot, then a separate Markdown-only completion review.
   No dependent S164 product implementation before S163 archive.

## Prior candidate evidence

Full draft 49289319877 at 42489a1dd1ac14925f92ae0cb23020efcdf2f52d
passed 2084 unit, 483 source integration, 539 tooling, seven
architecture and 772 measured SolidCraft cases, including exact public
example and API evidence (326.1 s). The earlier candidate at
e217a0da passed 3871 cases before public export. Both are historical
draft evidence, not acceptance of the S163 tree. Keep the failed
upstream persistent-member/dynamic-participation controls in research
#1026, #1030/#1032; do not broaden the bounded fixed-participant API.

## Accepted result

Ready 49296490847 passed in 266.6 s. Owner-policy merge #1031
integrated DEV at `3e434af854b29e33844d47468c124160f933efc9`.
Permanent primary 49297727975 passed in 326.6 s and published
`6b8a1c6d4d914069cee0de8e68e28addd3898aa7`. Snapshot
`snapshot/step0163` at `2a335c7b8c2c7e0d6be45de9cece4884898912e9`
retains the exact accepted tree `7c0dfe951853c46f97277501ca5fc10233e3ca54`.
Extended 49299067360 passed independently. See the [S163 review](../history/reviews/step0163-joint-cut.md).
