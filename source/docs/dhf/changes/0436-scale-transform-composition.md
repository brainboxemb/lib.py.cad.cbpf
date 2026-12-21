# Change 0436 — Ordered scalar Scale and rigid transformation composition (S167)

Refs #947/#948/#1048/#1051/#1053. Approved Scale composition target
from 2026-12-14 16:23 UTC. S166 permanent 49350892898 and exact
snapshot 492a0b16677df610b97fc64e44fc8220059760a6 verified.
Six direct SolidCraft geometry cases passed in 49352460754, research
head 55d4c9fef00a41805ff6dacae90bec59096f5d4b.

## Contract and scope

No new public signature. Extend the existing stable box Scale method
to an ordered chain of relative moves, owner-axis rotations about the
authored origin and fixed-point uniform or XYZ scale. Scale may
precede or follow a rigid transform; repeated Scale is retained as
separate managed operations. Example:

```python
from cbpf import Anchor, Box, Parameter

x = Parameter("position_mm", 10, unit="mm")
factor = Parameter("factor_n", 1.5, unit="")
model = (
    Box(6, 4, 6, anchor=Anchor.BOTTOM)
    .move(x=x, y=3)
    .scale((factor, 0.5, 2), origin=(2, -1, 1))
    .move(x=4, y=-2, z=3)
    .rotate(z=30)
)
```

The authored origin follows p'=o+S(p-o). Relative moves add their
displacement; a rotation about that origin keeps it fixed. The
rotation after a scale must use the transformed authored origin,
not the old source origin or the owner origin. Preserve exact
operation order and parameter identities. Do not equate the affine
shape with a rigid orientation: a nonuniform scale after an oblique
rotation can produce a skewed solid.

Only an exclusive stable box-rooted transform history in an
unannotated material owner is supported. Preserve linked definition
geometry before occurrence placement. The final chain is restricted
to these transform consumers: no Boolean, pattern, modifier, copy,
placement by datum, arbitrary source, external face/vertex/origin
reference, presentation, configuration, other adapter or dynamic
material set. No source count inference, new result registry or
change to existing unscaled modeling routes.

## Implementation and verification

ScaleIR implements the existing AuthoredOriginIR contract explicitly.
Derived multiplication of a length and a unitless scalar preserves
the operand roles in the existing BinaryIR; this handles inferred
parameter units without cloning parameter identities or inventing
unit-marker arithmetic. Ordinary authored expressions remain
unchanged. The parameter resolver and wire renderer share the
explicit role contract. Only the derived length-by-factor product
uses this metadata.

Use the existing same-receiver lineage and ownership validation:
allow Scale only in a final contiguous Scale/Move/Rotate chain,
and reject other consumers even after a rigid continuation. The
adapter independently checks stable source history and planned
consumer chain, preserves the existing rigid transform planner,
managed scale command and exact owner validation. No changes to
the SolidCraft runtime or production SCPF.

Verify inferred and explicit units, derived pivot evaluation and
serialization, repeated scales, forbidden downstream uses including
direct IR and independent references, exact root and component
ownership. Measure affine corner bounds and determinant volume for
uniform/XYZ scaling with move, optional repeat and rotate, and for
rotation before scaling; saved edits, exact receiver/feature identity,
unrelated witness and linked definitions. Retain all S166 checks and
the documented terminal example; extend documentation with the
supported transform composition. Full Ready acceptance, controlled
DEV merge, fresh permanent execution and immutable archive.
