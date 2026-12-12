# S146 preparation — Integrated consumer verification

Status: design-only follow-up after S145; do not activate S146 until S145 permanent qualification and archive are verified. Refs #946, #752 and catalog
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

## Reconciled consumer inputs — 2026-12-12

Read the actual catalog DEV at `8ccd5e65a478e1b960788f13c243e9c333ec775e`
and existing opening-lead-in candidate #435 at
`1da892ee6876ce1833f90722698fe696b2d9addd`. The latter retains
the old sketch-level repetitions and attempts a single chamfer on the
combined cut. It is not the requested applied-operation group.
The catalog candidate is not currently mergeable; its owner must reconcile
with the current catalog DEV before acceptance. No catalog source is
changed by this library research.

### Simple MFT — exact intended construction

Preserve the accepted stock construction and dog-hole revolve/pattern.
Only the slot construction changes: sketch one diagonal slot, cut it,
chamfer its named upper rim and repeat the complete applied operation
group. The following is proposed consumer code, not executed evidence:

```python
pitch_mm = self.hole_pitch_mm
along_axis = self.SLOT_CENTER_DISTANCE_MM / sqrt(2)
slot_spacing_mm = 2 * sqrt(2) * pitch_mm - self.SLOT_CENTER_DISTANCE_MM

with Sketch("Clamp slot", plane=board.face(Faces.TOP)) as slot:
    SlotCenterToCenter2D(
        (0, 0), (along_axis, along_axis), self.SLOT_WIDTH_MM
    ).move(x=pitch_mm, y=pitch_mm)

tool = slot.extrude(through_all=True)
with feature("Clamp slot"):
    cut = board - tool

finished = cut.chamfer(
    self.hole_chamfer_mm,
    edges=Edges.from_operation("Clamp slot", faces=(Faces.TOP,)),
    name="Clamp slot rim",
)
pair = finished.linear_pattern(
    [tool, finished], count=2, spacing=slot_spacing_mm,
    direction=Vector(1, 1, 0),
)
upper = pair.mirror(Plane.YZ, source=[tool, finished, pair])
return upper.mirror(Plane.XZ, source=[tool, finished, pair, upper])
```

At the nominal pitch of 76 mm the linear spacing is
134.96046148071045 mm along the diagonal. The positive quadrant end
coordinates along both X and Y are 76, 132.5685424949238,
171.4314575050762 and 228 mm. The independent catalog
`slot_sections(pitch)` oracle already derives these locations without
using the model's pattern commands. Mirror signs give all sixteen end
centers. Preserve the independent dog-hole stations and the existing
reference STEP bytes.

The earlier volume 7424484.788001691 mm³ assumes that the existing
0.5 mm dog-hole lead-in remains. This is not the target of catalog #433,
which requires the same 1 mm lead-in on both types of opening.
With W=805, D=555, t=18, stock corner chamfer k=20, dog-hole radius
r=10, slot radius R=12, center distance L=80, shared lead-in c=1:

```text
V = [W*D - 2*k² - 46*pi*r² - 8*(2*R*L + pi*R²)]*t
    - 46*pi*c²*(r + c/3)
    - 8*c²*(L + pi*(R + c/3))
```

The nominal expected result is 7423358.788834767 mm³, consistent
with catalog #435. Round-hole lead-in removal is 1493.3037080063484 mm³;
slot lead-in removal is 949.9704751541929 mm³. These are analytical
expectations, not measured results. Keep the existing 0.05 mm³
volume tolerance and all existing face/edge, edited-state and assembly
assertions. Check 46 full cones, 16 half-cones and 16 sloping planes,
the 62 cylindrical wall stations and the exact bottom profile. Retain
the independent reference comparison. Do not copy the catalog verifier
into the library or replace it with a total-volume-only test.

For command-history comparison, the slot portion should issue one
seed extrusion cut, one chamfer, one rectangular/linear feature-pattern
command and two feature mirrors, in dependency order. This excludes
the existing stock corner chamfer and dog-hole revolve/pattern.
Capture actual command groups, not whole-model totals attributed to
the slot. Measure identical runtime, model variants, verification scope
and saved-edit sequence when comparing previous and proposed authoring.

The diagonal direction and symbolic spacing, existing revolved cut
pattern history, component ownership and bottom stock anchor distinguish
this consumer from the S145 axis-aligned witness. Verify those
combinations explicitly before generalizing S145 evidence to the MFT.

### Flex Bench Dog — regression, not a forced migration

The current active path is
`models/components/flex_bench_dog/cbpf/flex_bench_dog.py`.
The actual source uses a single closed rounded cross profile with four
sketch fillets, not four coordinate-picked solid fillets. The sketch is
on an offset XY plane and the cut stops at the 4 mm root; the S145
face-attached rim contract does not automatically cover that geometry.
The top, bottom and collar bevels already use face-based selectors.
Do not reintroduce a solid fillet solely to exercise a new API.

Use the current independent geometry and existing configuration/edit
tests as regression evidence: Free volume 11711.40681062187 mm³,
Installed 11654.439532946024 mm³, bounds [-11,-11,-20] to
[11,11,20], 0.0001 mm dimensional and 0.05 mm³ volume tolerances.
Retain all five size edits with restore, combined height edits,
configuration toggle and edited reopens, logo and root surface checks.
Keep the existing independent STEP pin
`0b334add2ff25a4fab778487885b8f5c8bbaecf1`.
Four `sketch.fillet` operations and three `solid.chamfer` operations
are part of the current command contract. Do not change the physical
profile or its expectations.

### Ordered checkpoint

1. Confirm S145 full Ready run, owner-policy integration, permanent
   primary evidence and exact snapshot. No dependent implementation
   before this boundary.
2. Pin accepted CBPF source and the actual consumer inputs; reconcile
   the proposed scope with the live plan and current catalog owner.
3. Exercise the diagonal applied cut/modifier/pattern/mirror composition
   in a component with preceding applied features, with independent
   geometric oracles and saved dimension edits. Use the existing test
   layers and CI; no new runner.
4. Qualify the bounded library checkpoint at its exact revision.
   Separate any newly discovered public behavior from the approved
   composition scope.
5. Hand off the pin and relevant evidence to the catalog owner for the
   actual MFT standalone and assembly acceptance and Flex regression.
   Catalog adoption remains independent of library acceptance.

### Preserve existing consumer checks

The candidate standalone test at the pinned catalog revision performs
the existing cumulative edits below, then saves and reopens the edited
model. Independent arithmetic gives the following expectations; these
are design review values, not CAD observations.

| State (cumulative) | Expected volume (mm³) |
| --- | ---: |
| Nominal | 7423358.788835 |
| width_mm = 815 | 7523258.788835 |
| depth_mm = 565 | 7669958.788835 |
| thickness_mm = 19 | 8096203.347891 |
| hole_diameter_mm = 19.5 | 8109796.626604 |
| corner_chamfer_mm = 21 | 8108238.626604 |
| hole_pitch_mm = 75 | 8108238.626604 |
| hole_chamfer_mm = 0.7 | 8109474.583651 |

The pitch edit changes opening positions, not removed volume. This is
why exact station assertions cannot be replaced by volume checks.
The nominal gap between consecutive diagonal slot mouths is
28.9604614807 mm; at pitch 75 and c=1 it is 26.1320343560 mm.
Enumerating the 46 grid stations against all eight slot centerline
segments gives a minimum nominal dog-hole-to-slot mouth clearance of
29.7401153702 mm and a minimum of 29.2830085890 mm in the cumulative
edit sequence. These independent geometric checks rule out overlap
in the planned examples; the actual runtime still must verify geometry.

The current candidate command expectations include one
`solid.pattern.rectangular` (dog holes) and three `sketch.mirror`
commands. The requested authoring change should give two
`solid.pattern.rectangular` commands (dog holes and slots),
two `solid.mirror` commands with feature groups, and no
`sketch.mirror` commands in this worktop. Retain one
`solid.extrude`, one `solid.revolve`, two `solid.chamfer`,
one `solid.box` and the seven exposed parameters. This is a proposed
command contract, not a measured improvement. Update only those
history expectations in the catalog when the owner adopts the new
construction, not the geometry contract.

The standalone checks also perform an independent pitch edit and the
immutable historical worktop boundary comparison. The assembly checks
cover eleven placements and their envelopes, guide length 800→820→800,
worktop thickness 18→20→18, installed dog placement and fit, complete
interference checks after each edit, linked rails, exploded view and
the original seven-body reference comparison. Retain all of these
when adopting the new source. Assembly worktop position is initially
the root frame; this does not prove arbitrary turned-owner feature
mirroring. Keep the upstream C07 rotated-owner scenario distinct
unless a dedicated library witness proves it.

### Library test selection after reading existing regression modules

S145 already proves the exact four slot-rim edges, one/eight slots,
fillet and chamfer and saved scalar edits in the primary
`tests/integration/forge/test_named_cut_rims_geometry.py`. Do not
repeat that axis-aligned witness in another test module.

Two existing Extended tests must remain unchanged:
- `tests/integration/extended/test_worktop_feature_pattern_native.py`
  proves the earlier 51-hole, 12-omission board with grouped hole
  modifiers and sharp sketch-patterned slots. It is an independent
  earlier library contract, not the current 46-hole consumer.
- `tests/integration/extended/test_simple_mft_consumer_native.py`
  pins an older production source and STEP with 67 cylindrical walls.
  Its byte and import-adaptation assertions are intentional and must
  not be replaced with current consumer geometry.

The additional library obligation is a compact public-chain composition
test with a previous revolved cutter pattern, diagonal symbolic slot
spacing, bottom stock datum and component ownership. Prefer one
additional primary case using the current Forge fixtures; the complete
46-hole worktop, all eleven assembly placements and historical STEP
comparison stay with the catalog verifier rather than duplicating it
inside CBPF. If actual consumer execution identifies another gap,
reproduce the minimum failing chain before broadening library scope.

A compact proposed witness has a 220 × 180 × t plate, 4 mm
plan-view corner chamfers, four radius-3 round lead-in bores centered at
(x,y)=(±95,±30), and eight radius-4, L=20 diagonal slots with pitch
p=25. Use one positioned revolved bore cut, a 2×2 feature pattern
(190,60), then one named face-attached slot cut, upper chamfer and
recursive feature group. Share c=0.5 between the bore profile and slot
chamfer. With t=10 the independent volume is

```text
V = [220*180 - 2*4² - 4*pi*3² - 8*(2*4*20 + pi*4²)]*t
    - 4*pi*c²*(3+c/3) - 8*c²*(20+pi*(4+c/3))
```

At p=25 the positive-quadrant cap coordinates are
25, 39.1421356237, 60.8578643763 and 75 along both axes. Edit p to
24, t to 12 and c to 0.7, restore, then save and reopen the changed
state as appropriate. Independent cylindrical wall stations and areas,
cone stations and straight sloping faces must match at each state.
Check the original bore pattern and stock corner features are excluded
from the slot repetitions, including in the exact ordered feature
groups. The two rectangular-pattern commands have one and two selected
feature IDs respectively; subsequent mirrors have three and four.

A linked occurrence placed at (300,50,0) with 90° Z rotation shares
the same definition. Its expected bounds are [210,-60,0] to
[390,160,t]; its local points (x,y,z) map to (300-y,50+x,z).
If included in the case, check exact component ownership and world
geometry at independently transformed slot/bore bevel points, not just
a second body volume. The existing component placement and parameter
tests demonstrate the required fixture usage; no new transport or
test framework is required. This is a proposed test design, not an
implemented or qualified S146 test.

## Latest catalog decision — rechecked 2026-12-12

Catalog issue [#433](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/433)
has a later maintainer comment at 09:28:10 UTC: defer the additional
1 mm dog-hole and slot chamfers and feature mirroring to a later change.
PR #435 is not a release blocker for the accepted catalog promotion #436.
This supersedes the earlier MAIN suspension language. At the rechecked
catalog DEV `3acb37173c5cca0e516cf672051679f444198c14`, the actual
SimpleMFT source still has 0.5 mm dog-hole lead-ins and sharp slots.
The 1 mm shared lead-in and 7423358.788834767 mm³ oracle are the
deferred target, not the current accepted catalog state.

The compact library S146 case in #956 passed focused run 48983698075.
It verifies the requested chain on a smaller linked component with
four revolved bores and eight slots, including diagonal parameter
spacing, feature identities, measured geometry and edited reopen.
No CBPF product change was required. Full Ready qualification
48983854264 is independent and still required.

Do not force a catalog source or runtime-pin migration or hold a
catalog promotion on the earlier #433 wording. On future maintainer
authorization, reconcile #435 to the live catalog DEV, preserve the
approved existing release and use the accepted library source pin and
existing catalog acceptance checks. Until then leave the catalog code
and its current 0.5 mm/unchamfered-slot geometry unchanged.
