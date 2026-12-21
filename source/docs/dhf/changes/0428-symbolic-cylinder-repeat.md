# Change 0428 — Symbolically moved cylinder join repeat (S160)

Refs #475, #1014. S159 permanent and immutable archive verified.
The maintainer's continuation at 2026-12-13 17:02 UTC after the
concrete proposal is interpreted as approval of this bounded change.
Public behavior extension; no signature, neutral IR, serialization,
runtime or production SCPF changes. Pinned production SCPF
bd9f4a4749c72be115eec78637ebf75667770cb1 does not establish this exact
symbolic-move applied join contract; no production parity is claimed.

## Intent

```python
post = Cylinder(d=8, h=post_height_mm, anchor=Anchor.BOTTOM).move(
    x=-pcb_length_mm / 2 + 4, y=-0.5, z=2,
)
plate = plate + post
plate = plate.rectangular_pattern(
    post, count=(2, 1), spacing=(pcb_length_mm - 8, 12),
)
```

Repeat the exact immediate applied join of one exclusive unnamed,
unannotated cylinder and its relative BodyMoveIR chain. Preserve
original parameter expressions, dimensions, anchor and signed axis.
Default XY grid, start alignment, no reversal or omission, one
singular operation reference. Count includes the original and count
one remains editable. No ordinary symbolic-pattern Boolean operand,
named/grouped selection, transformed group, rotation, shared tool,
copy or new mirror mode. Unrelated ordinary Boolean operations and
existing sphere cut repeat remain unchanged. No model migration.

## Ordered work

1. Recognize the admissible move chain once in the SolidCraft policy.
   Distinguish the eligible singular immediate rectangular demand from
   mirror and grouped demands in the existing plan. Reuse the S158
   material-path and incoming-reference audit for all chain members.
   Validate before CAD edits, including across component definitions.
2. Accumulate wrapper positions and relative offsets using add_scalar
   and the terminal primitive center. Apply the original cylinder on
   the exact receiving body; reuse the existing feature-index binding
   and pattern emission. No separate body, Combine, synthetic authored
   geometry, coordinate freezing or neutral serialization changes.
3. Add source tests for expression and feature binding, exact authored
   identity, count one, multiple moves, signed axes/anchors, independent
   uses and unsupported selections. Retain all prior assertions.
4. Add neutral adapter and public component geometry tests with
   independent volumes, bounds and surface stations, actual seed
   feature, parameter changes, count growth/shrink and saved reopening.
   A consumer-shaped BusPrintBase witness with two patterns and later
   bores is separate from actual catalog migration.
5. Update API, specifications, verification, CHANGELOG and current plan.
   Cheap source feedback, measured feedback, complete Ready, owner
   integration, permanent acceptance and exact archive in that order.

Research #1014 run 49100751773 confirms the public moved-cylinder join
repeat is refused, while the moved-sphere cut repeat already works.
Engine runs 49092818645 and 49100337926 establish symbolic placement,
signed-axis and count-one feasibility, not the public extension.
Run 49101587420 passed three consumer-shaped sphere-repeat templates.
Do not expand sphere lowering based on those results.

## Comparison and candidate evidence

Pinned SCPF already lowers a translated primitive to its placement and
can apply it directly as a CSG tool. Its rectangular pattern uses typed
source selection and stable feature names, with a different public
signature. The existing SCPF rectangular-pattern contract test covers an
applied sketch cut, not this exact moved-cylinder join repeat. CBPF
retains its own observed feature binding and authored identity audit.
No production changes are necessary or included.

Source run 49139170588 passed all static and documentation checks,
1825 unit tests and 479 integration tests (30.4 seconds). The focused
SolidCraft job of 49139410033 passed four cases (40.1 seconds), including
two signed-axis adapter cases and the catalog BusPrint base with only
spacer construction replaced. The latter preserves connector cutouts,
notch, six bore walls and clearance, appearance, independent volume and
bounds at lengths 64 and 68 mm and after reopening. The catalog source
itself is unchanged. The separate verification module found the new
witness lacked its structured Given/When/Then test description; correct
that test metadata without changing its assertions. Full Ready remains
required.

## Accepted result

Full Ready 49139666569 passed at 85fb2509. Owner-policy integration
at 91d5a3f1 followed; permanent primary 49148293429 passed and
published 7eb9b8af. Immutable snapshot/step0160 824009c5 has the
identical source tree 34520e7901b3e3d36686d172dfbd0b3dd4254489.
See the [completed review](../history/reviews/step0160-symbolic-cylinder-repeat.md).
