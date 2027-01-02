# Change Request 0482 — Original profile edge groups

Step0199, #1205. Baseline: DEV 8655ec50, accepted snapshot ca1e2b131.

## Objective and API

Retain the original sketch entities and named segments when selecting
extrusion end rims or intersections of the surfaces created by them.
Use `Edges.from_profile(outer.profile)` and
`Edges.between(outer.profile, slit.profile)`. A named segment may also
be one operand of between, including a segment of an applied cut.
The `Shape2D.profile` reference identifies the exact authored entity,
not a new shape or a coordinate selection. Existing string selectors
and named operation selectors retain their behavior.

## Design

Resolve references against the receiver's authored history before
creating the modifier. Preserve the resolved operation/entity address
in the selection; the SolidCraft adapter binds the exact planned
extrusion and its observed sketch curve groups. Capture the original
side and cap names on the evaluated result. Bind current face pairs by
their original source, including split descendants. The existing
adjacency parser remains authoritative. No geometry-class specific
selection and no fixed SolidCraft feature or edge index.

For a numbered indistinguishable split face, only an explicitly
requested tangent chain may use exact neighboring seeds. Require the
actual resulting blend to cover the omitted edge; reject an unproven
chain. Ordinary exact selections must not accept inexact pairs.

## Limits

Finite directly applied sketch extrusions with retained material
history. No implicit whole-body copy/mirror ancestry, arbitrary
transforms, consuming Combine tools or generated sketch patterns.
No change to the SolidCraft runtime or MitCAD coverage.

## Acceptance

Test foreign and ambiguous references, split descendants, omitted
edge coverage and failure, multiple original entities and applied
cut segments. Run public saved geometry tests and the complete
primary/Extended gate. Compare the seven clamp fillet groups with
the actual research witness 53292482320. The catalog's separately
tracked bore corner difference (#694) is not resolved by a selector
change; retain the independent volume tolerance.
