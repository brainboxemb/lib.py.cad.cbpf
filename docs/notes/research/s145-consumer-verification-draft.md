# S145 preparation — Integrated consumer verification

Status: design-only follow-up after S144. Refs #946, #752 and catalog
brainboxemb/2026-011-04.cad.cbpf.catalog#433. Do not mix catalog changes
with the preceding library acceptance or stable promotion.

## Minimal witness before the full worktop

Author one named straight slot cut on an ordinary plate, with an unrelated
hole and outside corners. Select only its upper rim using the existing
`Edges.from_operation("Slot", faces=(Faces.TOP,))` contract and chamfer
1 mm. This is target syntax; S142's source inspection shows named HoleIR
and HoleCommand provenance, not yet named sketch-extrusion cuts.
Extend the same operation-generated face provenance and top adjacency if
needed; no global coordinate picks, duplicated slot geometry or new
selector API. Keep the four exact slot edges (two straight, two
semicircular), reject a missing/ambiguous name, and preserve the lower rim.

If this requires a product change, make it its own small change and
accepted checkpoint before full consumer verification. Do not enlarge
S144's logical span work to include a separate reference redesign.

## Simple MFT independent acceptance

The existing issue #946 defines 46 dog holes, eight slots, 17 omitted grid
stations, 24 mm slot throat, 80 mm center-to-center length and 1 mm upper
lead-in. Retain the current independent outer boundary and volume oracle.

For a stadium slot with radius r=W/2, center distance L, upper chamfer c
and plate thickness t, independently derive the per-slot removal:

- Straight-through area: A = 2 r L + pi r^2.
- Base removal: A t.
- Additional upper chamfer removal: c^2 (L + pi (r + c/3)).

The last expression integrates the area difference of the outward
parallel contour, rather than computing volume from the CAD result.
For eight disjoint slots use eight times that additional removal. Verify
16 semicones and 16 sloping planar sides on the upper lead-ins, exact
slot stations and 46 dog holes. The underside and outside geometry stay
unchanged. Keep independent checks for every existing opening, corner
and boundary; no tolerance changes.

One authored slot cut and chamfer, one linear pattern and two feature
mirrors should realize the requested sequence from #946. Test saved
pitch, thickness and common chamfer edits, reopening, standalone and
assembly placement. Compare command history and measured runtime against
the existing consumer approach without promising a speedup.
Use the normal existing test layers. Catalog adoption and MAIN promotion
remain separately governed.

## Concrete reference witness and implementation boundary

Catalog DEV inspection on 2026-12-12: `models/components/simple_mft/cbpf/simple_mft.py` already uses one face-attached sketch with `SlotCenterToCenter2D`, followed by through-all extrusion. The current checked nominal volume is 7425434.758476845 mm³ before slot lead-ins. For c=1, r=12, L=80, the expected eight-slot additional removal is 949.9704751541929 mm³; the target nominal volume is 7424484.788001691 mm³. This is a calculation from the existing independent baseline, not a measured result or a modification of the catalog expectations.

Minimal public target, using the existing feature context and selector:

```python
from cbpf import Box, Edges, Faces, Hole, Plane, Sketch, SlotCenterToCenter2D, feature

board = Box(200, 120, 10)
board = board + Hole(d=5).on(board.top)
with Sketch("Clamp slot", plane=board.face(Faces.TOP)) as slot:
    SlotCenterToCenter2D((20, 15), (40, 15), 8)
tool = slot.extrude(through_all=True)
with feature("Slot"):
    cut = board - tool
finished = cut.chamfer(0.5, edges=Edges.from_operation("Slot", faces=(Faces.TOP,)))
pair = finished.linear_pattern([tool, finished], count=2, spacing=35)
upper = pair.mirror(Plane.YZ, source=[tool, finished, pair])
model = upper.mirror(Plane.XZ, source=[tool, finished, pair, upper])
```

The two semicircular end centers of each slot are x=(20,40),(55,75),
(-20,-40),(-55,-75), each at y=±15. All slots have r=4, L=20.
The unrelated bore at the origin has radius 2.5 and sharp upper and lower
rims. For t=10 and c=0.5, total independent volume is
`200*120*t - pi*2.5**2*t - 8*((2*4*20+pi*4**2)*t+c**2*(20+pi*(4+c/3)))`.
No corner treatment is needed for this minimal witness.

| Layer | Concrete criterion |
| --- | --- |
| Frontend | A completed unsuppressed named cut participates in receiver operation names; unknown, duplicate, suppressed and foreign history fail. |
| IR | Existing Edges operation selector retains Slot and Faces.TOP; no new serialization. |
| Plan | Named direct face-attached extrusion cut is the exact earlier operation index; unrelated bore and repeats are not substituted. |
| Controlled topology | Four generated slot walls and the top cap select precisely four adjacent upper edges; reject stale/ambiguous provenance. |
| Real CAD | One slot with unrelated bore: exact four selected edge indices, independently calculated volume, two cone half-surfaces, two sloping planar sides and unchanged lower boundary. |
| Integrated CAD | Eight complete slots via the specified pattern and mirror group; one receiver, exact 16 end centers, 16 cone half-surfaces, 16 sloping sides; one authored slot and modifier. |
| Saved edits | Thickness, pitch and chamfer update all slots, restore and reopen; no extra cuts or tool bodies. |

The existing topology observer already records demanded operation-generated
faces before/after a command and binds exact adjacent edges. The narrow
source gap is in `ShapeIR.operation_names()` (named HoleIR only) and
`modifiers._operation_source()` (named HoleCommand only, beside edge
modifiers). Use the existing neutral CUT lineage for named operations and
admit direct target-bound sketch-extrusion cuts in backend selection.
Prove actual face identity and cardinal selection on a minimal witness
before broadening other cut families. No new topology registry or public
selector. If the measured witness succeeds, use an independently accepted
small S145 checkpoint for the product reference extension; full catalog
verification and adoption can follow separately rather than holding DEV.

For the measured minimal witness, inspect the actual pre-modifier edge
and face observations independently of the selector. The bound edge
indices must be exactly the four edges adjacent to a Slot-generated wall
and the top face, with lengths [20, 20, pi*4, pi*4] and no unrelated
bore or outside edge. After chamfering, each straight sloping surface
has area L*c*sqrt(2), each semicircular conical surface has area
pi*(2*r+c)*c*sqrt(2)/2, and each semicylindrical wall has area
pi*r*(t-c). Check the lower sharp slot boundary remains two straight
edges and two semicircular arcs with unchanged lengths. The independent
through bore remains full height. Saved pitch edits from 35 to 32 mm,
thickness from 10 to 12 mm and chamfer from 0.5 to 0.7 mm keep all
slots disjoint; update analytic expectations and restore.

Unit targets: immediate named cut and earlier cut after an unrelated
hole, for both fillet and chamfer; exact operation name and typed face
in IR, exact extrusion command index in the plan. Unknown name, duplicate
name, suppressed cut and copied/foreign receiver fail closed. Controlled
topology cases exercise exact four wall/top adjacencies, stale generated
face identity and ambiguous cardinal top face. The existing selectors
and topology observer already cover those invariants; no parallel
implementation is needed.
