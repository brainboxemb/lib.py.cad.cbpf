# Change 0435 — Editable positive material scaling (S166)

Maintainer-approved Scale target, 2026-12-14 16:23 UTC; refs #947/#948,
#1036/#1048. S165 permanent and immutable archive verified; retrospective
#1047 integrated. General oriented side-set participation remains open.
The stable scalar Scale subset is independent of that unresolved capability.
Do not freeze dynamic participants or claim Split-side composition.

## Objective and public contract

Add `Shape.scale(factor: Scalar | tuple[Scalar, Scalar, Scalar], *,
origin: tuple[float, float, float] = (0, 0, 0)) -> Shape`.

```python
from cbpf import Box, Parameter

resize = Parameter("resize_n", 1.25, unit="")
model = Box(20, 10, 4).scale(resize)
```

Uniform scalar or independent XYZ factors, strictly positive, finite
and dimensionless, retain editable expressions. Origin is a finite
literal point in the material owner's coordinates (mm); default is
the owner origin. Geometry transforms by p'=o+S(p-o). Factor one
remains a managed feature, including a symbolic factor initially one.
Anisotropic (2, 0.5, 1) on 20 by 10 by 4 stock yields 40 by 5 by 4,
volume 800 mm³. Scale is a same-receiver material transformation,
not a new occurrence or partition. Linked occurrences share edited
definition geometry; their rigid poses do not change.

Initial bounded scope: one exact current box with supported relative
moves, root or unannotated component definition. Final result only in
this milestone; no downstream operation/datum, associative centre or
vertex, symbolic pivot, configuration, final metadata, other adapter,
arbitrary histories or dynamic result-set consumption promised.
The public signature is an additive extension; no existing model
requires migration. A subsequent scale-composition step must prove
the affine authored-origin and reference semantics, not inherit the
unchanged source origin. Do not equate this initial terminal usage
restriction with variable result cardinality.

## Architecture and compatibility

Pinned production SCPF 0baee90cba948910821673293c2c58b8c58673f5 has
no corresponding Scale API/IR/normalizer/adapter route in the inspected
owners (see #948); no production changes or runtime upgrade.

Reuse the exact authored Shape owner and neutral same-receiver
transform lineage. A typed ScaleIR retains the scalar or XYZ factor
expressions with dimensionless field metadata and literal owner-local
pivot. No engine handles, coordinates evaluated from backend topology,
new result registry or separate occurrence transform. Preflight
exclusive stable material source and terminal initial use. Preserve
the neutral positive factor rule; the pinned SolidCraft adapter
separately requires 1e-9 < evaluated factor < 1e6. Reject unsupported
initial values before CAD commands, preserve expressions in the wire.

One managed solid.scale operation retains the observed receiver
identity. Independently validate the complete owner inventory, no
created or removed bodies, no unrelated changed body, and exact
feature identity. Allow no changed body only when all evaluated
initial factors equal one. Record the same handle as consumed and
retained by the existing ledger, not a copied body. Definition
geometry is realized before occurrence placements. MitCAD refuses the
unsupported operation explicitly. Threaded sources and nonrigid
occurrence transforms remain outside this scope.

## Ordered work and acceptance

1. Activate step0166 in the implementation candidate. Add neutral
   ScaleIR, public entry, exact owner registration and rejection,
   dimensionless factors and fixed pivot serialization.
2. Extend the existing scalar planning and SolidCraft command binding,
   preflight source eligibility, numeric range, unannotated terminal
   use and other adapter refusal; independently verify exact feature
   and material/owner transition before ledger commit.
3. Add API, specification, verification and source/file equivalence.
   Test invalid factors, wrong parameter units, wrong pivot, stale and
   cross-owner references, unsupported source histories/continuation.
4. Measure exact affine bounds and determinant volume on asymmetric
   stock; uniform, XYZ, origin default and nonzero pivot, source edits,
   factors including initial one and returning to one, invalid saved
   factor and restoration, same feature and reopening.
5. Verify rotated linked definitions before placement, unchanged
   occurrence poses and unrelated witness. Regress accepted Split and
   previous composition/ownership tests. Full current-head/base Ready,
   existing authorized DEV merge, permanent acceptance and exact archive.

Evidence: #1036 run 49329896095 verified 26 direct-engine cases,
including factor one, invalid factor recovery and rotated linked
definitions. This is feasibility, not public acceptance. At concave
Split x=8 fixed-name Scale leaves an added arm unscaled (684 versus
540 mm³); preserve #1032 and #1030, and do not claim dynamic support.
General Split side references, Keep modes, associative scale pivots
and broader composition remain planned.
