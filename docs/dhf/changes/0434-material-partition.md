# Change 0434 — Editable material partition (S165)

Maintainer direction 2026-12-14 16:23 UTC. Refs #947/#948/#1036/#1044.
S164 permanent primary and immutable archive verified. Public API
extension, staged implementation within the approved Split/Scale target.

## Objective and approved target

A plane partitions one authored material source. Its complete result
is a material set, not a component, occurrence or pair of guaranteed
scalar bodies. The user-approved target is:

```python
parts = stock.split(Plane.YZ.move(x=section_mm), keep=Keep.BOTH)
left = parts.negative
right = parts.positive
```

POSITIVE means the half-space along the oriented plane normal;
NEGATIVE means the opposite. BOTH (default) retains the full partition.
Each side is itself a material result set. Side references must not be
defined by result index, display name, geometry sorting or a frozen
initial body list. A side can have multiple disconnected members.
Keep.POSITIVE and Keep.NEGATIVE eventually retain only the selected
half-space; selection of a side and deletion of the other side are
different operations and must have explicit observable semantics.
The end goal permits downstream operations on the selected side where
supported. No promise of arbitrary per-member identity.

## S165 accepted-scope target

Implement the first complete terminal partition, preserving both sides.
Public entry `Shape.split(plane: Plane | ConstructionPlane) -> Shape`.
A later compatible keyword extension provides the approved Keep modes;
do not expose unimplemented Keep modes or side accessors in this
candidate. Existing Shape result type, owner registration and neutral
plane intent are reused. The whole result is terminal for S165.

```python
from cbpf import Anchor, Box, Parameter, Plane

section_mm = Parameter("section_mm", 7, unit="mm")
stock = Box(20, 8, 6, anchor=Anchor.BOTTOM).move(x=10)
model = stock.split(Plane.YZ.move(x=section_mm))
```

The example has two closed bodies of 336 and 624 mm³, total 960 mm³.
A concave source may produce three or more bodies and valid saved
edits may change the result count. A plane missing the stock is an
explicit backend error, not a successful one-piece split. Restoration
of a valid plane must recover the same managed feature.

No side selection, separate keep modes, chained scalar operation,
pattern, Boolean, naming, configuration, per-piece presentation or
dynamic-set consumption is promised in S165. This is a staged delivery
decision within the approved end goal, not a substitute final contract.
Explicitly refuse unsupported uses before CAD commands. Independent
roots and supported component-local definitions remain independent.

## Architecture and compatibility

Pinned production SCPF 0baee90cba948910821673293c2c58b8c58673f5 has
no Split or Scale method/IR/normalizer/adapter route in the inspected
owners; this is a CBPF extension, not routine parity. No existing public
signature, consumer model or production code changes. No runtime upgrade.

Use immutable neutral partition intent referencing one exact source
ShapeIR and existing Plane or ConstructionPlaneIR, in owner axes.
Lineage exposes a partition boundary, not a continuing scalar receiver.
Use the existing dependency scheduler and BodyExecution material ledger;
one stable scalar source is consumed and the observed complete set
recorded as the new live result. No second registry or private CAD names
in IR. The planner owns source eligibility independent of initial count.
Reuse construction-plane command and observed feature binding.
SolidCraft realizes definition geometry before occurrence placement.
Require one managed split feature, observed retained/created membership,
distinct identities and independent owner inventory validation before
committing the ledger. MitCAD must explicitly refuse unsupported neutral
intent. Do not synthesize Boolean cutting tools or rebuild on edits.

The later side-selection design must prove the oriented partition of
every member and saved replay across changing counts. The measured
SolidCraft original-name positive/sole-created negative rule is only
valid as a bounded two-piece binding; the original name is not the
whole positive side of a concave partition. Keep #1030 and #1032 open.
No geometry lookup, suffix guessing or fixed list workaround.

## Ordered work and acceptance

1. Activate step0165 only in its implementation candidate. Preserve
   immutable S164 and its evidence. Add public/IR intent and atomic
   owner registration, serialization, source/parameter dependencies.
2. Extend planner and exact plane binding for a stable scalar source.
   Reject terminal-result downstream uses and unsupported adapters
   before any CAD commands. Prove no backend dependencies in frontend/IR.
3. Add the managed SolidCraft split command and response validation to
   the existing adapter and ledger. Check missing feature, duplicate,
   foreign, missing or unexpected effects and unchanged unrelated bodies.
4. Add functional/backend specification, verification IDs and executable
   public example. Prove source/file equivalence and exact neutral units.
5. Measure standard/translated/oblique plane, editable plane offset and
   angle, source dimensions, invalid saved edit and recovery, concave
   2→3→2→3 partition, and linked definition before placement. Verify
   independent bounds, volume conservation, exact material membership,
   unchanged witnesses, feature identity, and reopening.
6. Regress existing patterns, scalar operations, joint cut, occurrence
   patterns and plane consumers. Full current-head/base Ready acceptance,
   authorized DEV integration, permanent acceptance and exact archive.
   Record the final review only after completion.

For root example x=7, h=6, width 8: Vnegative=336, Vpositive=624.
At x=12 and h=9: 864 and 576, total 1440. For the research U-stock
with through slot x=5..20 and y=-2..2, total volume=180h; crossing
the bridge changes the number of bodies. Use independent piece
bounds/volumes, not only total volume, to reject incorrect partitions.

## Evidence and follow-up

#1036 run 49329896095 passed 26 engine-level cases. Earlier
49308835673 verifies both oriented sides and fixed downstream cut
binding; 49309087331 proves concave changing cardinality; 49326953379
proves rotated linked definitions and editable construction plane.
These are feasibility results, not public API acceptance.

After S165, implement semantic half-space access/retention in separate
ordered packages, preserving unsupported dynamic cases rather than
overstating support. Scale's approved target is `Shape.scale(factor,
*, origin=(0, 0, 0))` with uniform or three positive dimensionless
factors, symbolic edits, fixed owner-local point and associative
centre/vertex references using existing reference conventions,
downstream composition and complete sets as supported. Initial scale
scope is stable scalar material and fixed point; identity factor one
remains managed. Occurrence scale, negative/zero factors, threaded
metadata and dynamic complete-set scaling are not initial support.
The research counterexample at split x=8 gives 684 instead of 540 mm³
after fixed-name scaling, so do not claim dynamic set behavior.
Scale is dependent and not implemented before S165 acceptance.
CNC relief remains a separate approved research direction.
