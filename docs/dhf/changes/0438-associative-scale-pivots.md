# Change 0438 — Receiver-relative associative Scale pivots (S169)

Refs #947/#948/#1048. Maintainer approved the proposed public API on 2026-12-15 at
07:12 UTC. Implement the bounded S169 candidate; accepted 2026-12-15.
See the [S169 review](../history/reviews/step0169-associative-scale-pivots.md)
for exact Ready, permanent and archive evidence. S168 is accepted and archived
at d6a720b2; Ready 49374178099, permanent 49375899140 and Extended
49377130408 passed. Current DEV 3ae4d9e4 includes its retrospective.

## Objective and public contract

Add a point-only, receiver-relative scale pivot without changing the
existing fixed-point contract, transform order, material ownership or
rigid datum meaning. Approved API:

```python
from cbpf import Anchor, Box, Parameter, ScalePivot

factor = Parameter("factor_n", 1.5, unit="")
stock = Box(60, 40, 10, anchor=Anchor.BOTTOM).rotate(z=30)
model = stock.scale(factor, origin=ScalePivot.center())
model = model.scale(
    (1.2, 0.75, 1),
    origin=ScalePivot.vertex(Anchor.BACK_TOP_RIGHT),
).rotate(y=20)
```

This is S169 usage, not executable S168 behavior. The existing
`Shape.scale(factor, *, origin=(0, 0, 0))` retains its default, positional
factor forms, length units and positive-factor validation. The
origin union is literal XYZ or an immutable ScalePivot value.

- `ScalePivot.center()`: midpoint of the current owner-axis bounding box,
  following edits of the exact current receiver. This is not a mass
  centroid and not necessarily the authored origin.
- `ScalePivot.vertex(anchor)`: exact material corner identified on the
  original authored Box by a full three-axis Anchor label, following the
  ordered geometry history. It is not a corner of the current bounding box
  after rotation or anisotropic scale. Reject face/edge/centre labels.
- A selector is relative to the receiver of this Scale call. It does not
  carry another Shape, backend body name or engine topology identifier.
  No external-body pivot, arbitrary point expression or implicit closest
  vertex selection is introduced.

No changes to existing Anchor semantics or Reference (which represents a
point and rigid orientation). Do not use scaled bodies as rigid frames,
and do not enable external face/datum operations by removing existing
guards. No additional Shape roots, material result types or registries.

Initial scope: stable Box, Sphere, Cylinder and ring Torus with exclusive
ordered Move/Rotate/Scale
history, uniform and XYZ factors, root owner or unannotated root-level
component definition including linked occurrences. Include repeated
centre and Box vertex Scale in either order and subsequent rigid transforms.
Build definition geometry before captured occurrence placement, as the
existing AssemblyExecutor does. Both centre and vertex cases in this
order passed #1069, including initial factor one and invalid-factor
recovery after saved reopening. Do not support editing an already placed definition
via owner-local direct commands: SolidCraft 0.61.0 specifies world-space
solid.move origin and axis. The retained post-placement test demonstrates
the mismatch if owner-local coordinates are sent after placement.
Curved-primitive centre support uses the same public selector. New
research #1073 proves the same relative-centre rule on anchored Sphere,
Cylinder and Torus; their initial centre displacement is the negative
symbolic anchor offset. A frustum instead requires its actual affine
support intervals (#1070). Include the three symmetric primitives for centre selection, as proposed
in the latest work report; the asymmetric support extension remains a
separate decision. No generic
curved vertex or arbitrary topology support.
Dynamic sets, downstream Boolean/pattern/modifier use, presentation,
configuration, sheet metal and MitCAD remain outside this step.

## Compatibility

Production SCPF at 0baee90cba948910821673293c2c58b8c58673f5
(`brainboxemb/lib.py.cad.scpf`,
`cadlib/src/scpf/frontend/shape.py`) exposes move and a rigid transform
with origin but no scale method. This is a CBPF extension, not production
parity or a replacement for its transform behavior. Existing CBPF literal
Scale, unscaled primitives, Reference, Anchor and other existing operations
are unchanged. No migration, runtime change or production repository write.

## Neutral model and adapter responsibilities

For a centrally symmetric primitive, track a material point by a vector
d relative to the authored origin O. For a Box, derive its initial
centre or corner from its symbolic dimensions and authored bounds anchor.
The owner-local offset is not a second model operand.

- Relative Move: O translates; d is unchanged.
- Rotate about authored origin: O is unchanged; d rotates in the existing
  XYZ order.
- Scale about any point: d' = S d. For a fixed point use the existing
  affine origin rule. For an associated point with relative vector p,
  O' = O + (I - S) p.

Use existing neutral scalar types, sin/cos and explicit length-by-unitless
products; preserve declaration identities and inferred or explicit units.
Compute only required relative points. Do not recursively expand absolute
point expressions through a separate transform graph, create artificial
input parameters, or evaluate an edit-dependent point to a fixed number.
The pinned SolidCraft 0.61.0 move LengthExpr schema documents a maximum
of 4096 characters per expression. The adapter must explicitly detect
unsupported generated expressions before issuing geometry commands;
never truncate, substitute initial values, or introduce hidden input
parameters just to fit the limit. The long-chain probe #1068 confirms that the runtime rejects a generated
overlength rotation origin without changing bodies, owner inventory, or
feature history (49386993986, c56a4818). Research #1072 shows that
the observed rotation feature parameter table exposes translations and
angle but not the derived rotation origin coordinates. There is no
verified origin-alias reuse path; do not infer undocumented aliases.
Further expression-sharing or lowering design is independent if required.
Keep the existing fixed XYZ serialization; give associated selectors
typed, distinguishable neutral serialization. Keep source and lineage
exactly one same-receiver transform. The existing ShapeIR validation
of scaled histories (zero wrapper position, unchanged receiver name,
no feature annotation) remains intact. Do not weaken the existing
center-position and orientation-frame reference guards: a derived
material point does not make the scaled body a rigid datum.

The current bounds centre of an asymmetric frustum needs analytic support
intervals after its actual affine history, not the transformed original
centre. Existing ConeIR owns original support semantics; generic affine
support is separate research, not a reason to add an engine-specific
geometric classifier to IR. Do not broaden a rigid Frame to hold skewed
geometry.

The SolidCraft adapter retains its stable-source scope, single-result
demand and existing fixed-owner effect/identity checks. The plan carries
only the exact receiver and semantic pivot intent. For centre use the
managed centre selector. For vertex, the existing topology executor
observes only the live receiver's edges, checks finite evaluated point
coordinates, distinct names and exactly three incident edges with matching
endpoints, then binds the engine's edge-qualified vertex selector. Do not
store engine edge names in neutral IR, resolve from another owner, or fall
back to raw XYZ selection when topology is ambiguous. Preserve positive
factor-one feature identity and explicit refusal of unsupported cases.
Other adapters continue to reject unsupported Scale.

## Verification and ordered work

1. Public API approved on 2026-12-15; current DEV and exact S168 evidence
   reconfirmed. Allocate S169 and Change 0438.
2. Implement minimal neutral selector and relative point math, reusing
   origin/history/scalar owners. Frontend and direct IR validation, exact
   source identity, compatible fixed XYZ serialization, resolved units
   and parameter dependencies, invalid selector and unsupported scope tests.
3. Extend the existing typed command, planning and topology binding paths.
   Verify exact wire selector, initial factor-one, owner and effects.
   Fail closed on missing, duplicate, nonfinite or ambiguous edge data.
4. Replay independent geometry cases: all eight original Box corners
   after affine history; centre/vertex in both orders; XYZ rotations and
   explicit/inferred units; length, width, height, displacement, rotation
   and factor edits, factor-one, saved reopening; coincident witness and
   exact owner/feature identity. Shared-definition cases from #1069,
   preserving both rigid occurrence poses and exact receiver despite
   duplicate authored labels.
5. Update public API/specification/verification, documented examples and
   changelog, compare existing behavior, run focused cheap checks then
   complete Ready acceptance, controlled DEV merge, fresh permanent
   qualification and immutable archive. No dependent step before acceptance.

## Evidence available before implementation

| Research | Result |
| --- | --- |
| #1064 / 49375533690 | Four current bounds-centre witnesses for curved primitives |
| #1065 / 49376300749 | All eight edge-qualified Box corners after affine history and coincident witness |
| #1066 / 49376774196 | Asymmetric frustum centre followed by derived-origin rotation |
| #1068 / 49384678176 | Four repeated pivot cases using generated neutral expressions, inferred/explicit units and three-axis rotation |
| #1069 / 49385807906, 49387389258 | Four centre/vertex definition-before-placement cases passed, including initial factor one, invalid-factor recovery and saved edits; retained post-placement centre rotation failed after scale stage passed (vertex post-placement not reached) |
| #1070 / 49386086615 | Generated oriented asymmetric frustum support expressions and saved edits passed |
| #1068 / 49386993986 | All four repeated pivot cases replayed; generated overlength rotation origin rejected without geometry, ownership or timeline changes (5/5 focused cases passed) |
| #1068 / 49484293088 | 5/5 focused cases passed; repeated pivot cases now also verify all twelve edges against the independent transformed vertex cloud throughout replay |
| #1072 / 49484551440 | First rotation geometry correct; rotation-origin feature aliases unavailable through observed parameter table; retained negative research case |
| #1073 / 49484591957 | 3/3 anchored Sphere, diagonal Cylinder and Torus centre/derived-origin replay cases passed using existing symbolic anchor offsets |

Keep research branches unmerged. This design and research are not acceptance evidence for the public
candidate. The actual adapter and public model tests must pass.
