# Change 0348 — S134: Symmetric rounded slot modeling (#752)

Status: revised modeling investigation, 2026-12-09.
Accepted S133 source: `3555e92d0377154c0b580289580f858210fa4173`;
snapshot: `e516b0b0abac87a47db8391dfc7f788f4bbbefd6`.
Investigation base: `39417edcf65fa09a1752c299ef435be0369550a1`.
Production SCPF main: `92a32a8d08ae7dd50579a19f72edfaf21c3ce5f9`.
Catalog adoption remains separate, #260, after the design is accepted.

## Design intent

Express one rounded L-shaped quarter of the cutting profile and reuse
its symmetry. Round the upper perimeter of the complete cutting solid
before subtraction. Round the slot opening where it meets the outer
stem, including the transition into the lower insertion chamfer.
Keep the slot roof at z=-4 and the stem from z=-20 to 0.
The quarter contour extends 1 mm below the stem and 1.2 mm outside
its nominal radius. Study 1.5 and 1.6 mm slot widths, zero and nonzero
taper, 0.5 mm corner and root radii, 1 mm lower chamfer. The outer
radius 0.2 or 0.3 mm is provisional, not an accepted design dimension.

## Public modeling alternatives and implementation impact

The intended 2D composition is one quarter reflected twice and
united into one contour before extrusion. CBPF already offers
independent contour reflection and 2D Boolean authoring, but
ExtrudeTranslator._material accepts only two strictly nested
rectangles/circles with literal containment. It cannot unite the
touching polygon quarters. Sketch.mirror copies curves and does
not remove shared boundaries. Do not silently substitute four
overlapping sketch loops or add an unapproved planar kernel.

Test two existing public constructions instead. The first uses
one directional Path2D, a single extrusion, two solid copy/mirror
and join operations, then a top-face fillet and one cut. The
radius on the Up element rounds its starting vertex, the inside
corner, not the preceding outside corner. The second uses a
semicircular vertical path extruded symmetrically in XZ and YZ;
the two cuts intersect and leave central roof junction edges.
It cannot independently set roof and corner radii.

The executable candidate sources are in
tests/integration/forge/fixtures/split_stem_mirrored.py.txt and
split_stem_two_cuts.py.txt. They deliberately do not use the proposed
cut-vertex extension. The test checks measured independent volumes,
one closed stem, Z bounds, roof plane and saved width/taper edits.

No product source, public signatures, IR or protocol changes in
this investigation. The original implementation is preserved in
the PR history at 469341e8 but removed from the current diff so
the experiment tests accepted CBPF alone.

## Independent geometry results

CadQuery 2.8.0: construct one rounded quarter, fuse its XZ reflection,
then fuse the YZ reflection of that half; clean coincident boundaries.
Both widths produce a single valid tool, one top plane before fillet,
and zero symmetric solid difference against the direct rounded
cross tool after top fillet. The latter is an independent reference,
not recommended model code.

| Stem diameter | Slot width | Mirrored cutter volume after cut | Two roof cuts volume |
| ---: | ---: | ---: | ---: |
| 20 | 1.5 | 5333.239518958 | 5341.797151893 |
| 20 | 1.6 | 5274.569835999 | 5284.354572848 |
| 20.2 | 1.5 | 5390.215656825 | 5398.785006463 |
| 20.2 | 1.6 | 5331.160784109 | 5340.961175095 |

All volumes in mm³, include lower chamfer and exclude outer-mouth
fillet. Both alternatives yield valid closed solids. The two cuts
are not geometrically equivalent.

For the mirrored tool, select independent mouth edges using adjacency
of the stem's axial cylindrical/conical outer faces and the remaining
non-horizontal slot faces. Exclude seams, cap faces and edges between
two outer faces. After an early chamfer, 24 edges are selected
(16 without the chamfer). Both radii 0.2 and 0.3 give valid closed
solids in all four early-chamfer states. Late chamfer after mouth
fillet on the four circular bottom perimeter arcs gives invalid
solids in all eight tested cases. Do not claim this proves all possible
late-chamfer constructions impossible.

| Stem diameter | Slot width | Mouth r=0.2 volume | Mouth r=0.3 volume |
| ---: | ---: | ---: | ---: |
| 20 | 1.5 | 5331.818391058 | 5329.982881661 |
| 20 | 1.6 | 5273.129518155 | 5271.269161996 |
| 20.2 | 1.5 | 5388.795264455 | 5386.962812405 |
| 20.2 | 1.6 | 5329.723341969 | 5327.866151976 |

At r=0.2 four equal-area conical chamfer faces remain within 2e-8 mm²
in each state. Rotated Boolean difference was zero for three states,
but the fourth returned an inconsistent whole-body difference despite
equal chamfer areas and valid solids; do not treat it as a proven
symmetry result. Investigate independent section or surface checks.
This is geometry feasibility only, not a stress or strength proof.

## Original selector investigation, retained for traceability

Run 48280471576 on 8512d86e passed both selected SolidCraft cases:
all four exact tool edge names and adjacent face pairs survived a
sharp cross cut. Runner 49.8 s, backend 3.5 s, two CLI launches.
Candidate extension reused named vertex picks by observing two
adjacent sketch curves, their common vertex and extruded endpoints,
then binding the surviving edge name on the receiver. It modified
ShapeIR, frontend normalization, named_edges and modifier planning;
no new API or serialization. The final match did not independently
compare the saved face pair and permitted shortened edges. It did
not address outer-wall/slot-wall intersection edges.
Candidate runs 48281622058, 48282034517, 48282185051 stopped at
import ordering, invalid test selection and formatting respectively.
48282368409 stopped on mismatched PR checkout parents. No candidate
runtime qualification was obtained. Those avoidable failures remain
part of the retrospective. No need to qualify obsolete code.

## Ordered work and acceptance

1. Run the existing public examples on SolidCraft, measure operation
   count and time. Verify complete saved width/taper transitions.
2. Investigate exact slot/outer-wall intersection face identities and
   the 24-edge set, including the lower chamfer and roof transitions.
   Use observed identities for an isolated feasibility probe; no
   coordinate fallback or speculative new selector. Compare geometry
   with the independent reference, symmetry and residual chamfer.
3. Recommend the simplest verified construction. If it requires an
   extension, document the specific public contract and design impact
   for owner approval before changing the library. Prefer 2D symmetry
   and one extrusion if supported, not manual 12-point cross code.
4. Integrate only useful evidence and examples after acceptance,
   restore inherited focused build configuration and coordinate the
   I020 track. Retain required Ready, permanent acceptance and archive
   if a software step is accepted. No catalog source change or new
   product design dimension without separate acceptance.

## First SolidCraft evidence and next probe

Run 48287232943 on 5d6ecc32: static gates and three affected module
jobs passed. Mirrored construction passed the complete save/reopen
and width/taper edit/restore sequence, including all independent
volumes and roof plane. Two-cut construction failed at creation
of the second sketch because both used the default name Sketch.
Use distinct explicit names; this was an avoidable authoring error,
not a geometry failure. Runner 48.4 s, backend 5.8 s, one batch
container, three CLI launches, session wall 3.5 s.

Independent rotated surface sampling addressed the inconsistent
whole-solid difference. For each of the eight early-chamfer states,
rotate 1315–1333 boundary samples by 90 degrees and measure their
distance to the original exact faces. Maximum error 0.000147 mm.
This is sampled symmetry evidence, not an exact Boolean-equivalence
proof; the residual chamfer areas agree in all four quadrants.

Next SolidCraft probe uses the successful mirrored construction and
selects observed exact outer/slot face pairs directly at the
command boundary. It checks all four width/taper states at r=0.2,
including residual chamfer areas. This is intentionally a feasibility
probe, not a public API, and it must not be copied as consumer code.

Run 48287651182 stopped at format before CAD (1.4 s runner).
Run 48288054335: mirrored construction passed again. The two-cut
candidate builds and reopens at nominal width, but changing width
1.5 to 1.6 gives 5281.134824038 instead of 5284.354572848 mm³
(delta -3.219748810 mm³), with no reported edit errors. No tolerance
relaxation; this is a real replay discrepancy against the independent
reference. Runner 47.3 s, backend 6.0 s, four CLI launches and
3.7 s session wall. Fail-fast prevented the mouth case from running.
Keep the failing two-cut assertion in the draft; do not keep
rerunning it while independently investigating the mouth. Isolate
the mouth in its own primary file and select it alone. Capture exact
pre-cut operand face records and post-cut adjacency for the design.

Run 48288505604 stopped at formatting (2.0 s), before SolidCraft;
apply the exact formatter diff.

Downloaded and audited actual traces from run 48288054335. The
mirrored initial session contains 33 request records, including
five parameter additions, one sketch, one extrusion, two copy
operations implemented through solid.move, two mirrors, two source
removals, two joins, one lower chamfer, one upper fillet with 16
references, one cut and measurement/save. The two-cut initial
session contains 27 request records, two sketches, two extrusions,
two cuts, one chamfer. Counts include queries and session setup;
not a controlled time comparison. The four mirrored edits reported
12, 5, 11 and 5 recomputations with no errors and measured geometry
passed. The two-cut edit reported six recomputations and no error.
Both original two-cut sketch inspections report one degree of
freedom, with the three-point arc not fully constrained (line
entities fully constrained). CBPF sent symbolic endpoint expressions
and the fixed through point (0,-4), correctly. A likely replay cause
is the unconstrained arc center; inspect the edited sketch/arc
before attributing the volume discrepancy to either system. Do not
change the expected volume or declare ArcTo generally broken.

## Exterior blend evidence and revised probe

Run 48288904640: static gates passed; exact selection of the 24
non-horizontal outer/slot intersections succeeded. SolidCraft
did not respond to the single radius 0.2 fillet within its 60 s
response timeout. Backend duration 68.7 s; cleanup reported incomplete
runtime lifecycle evidence. The evidence collector subsequently failed
on a JUnit failure plus teardown error for the same case. Reported
to the infrastructure track separately; no timeout increase or
qualification workaround.

Downloaded actual mouth-provenance.json from the failed run.
All 35 post-cut face records are exact. The original cylindrical
side F1:side survives, while the chamfer becomes four distinct
faces with split names. The 24 selected edges comprise eight
chamfer intersections, eight long side intersections and eight
curved upper transitions. Five more edges join the outer side to
the cutter's horizontal roof face F4:top: four slot openings,
one crossing the cylinder seam. Our initial horizontal exclusion
incorrectly omitted those five. Full mouth = 29 edges, not 24.
All opposite slot face names in this set are exact pre-cut tool
names. Split chamfer names are observed, not parsed as a new
public or backend identity convention.

Corrected independent reference selects the full mouth and verifies
each opening in order +Y, -X, -Y, +X (7,7,7,8 edges at nominal
cylindrical state). Sequential radius 0.2 blending is valid in
all four independent width/taper states. Nominal stage volumes:
5332.884237725, 5332.528955565, 5332.173672981, 5331.818391046 mm³.
Final volumes at width 1.6 are 5273.129518161 (Installed) and
5329.721089324 (Free). Nominal Free final 5388.795265720.
The earlier CadQuery partial selection propagated across tangent
roof transitions; SolidCraft explicit selection must not assume
that behavior. Try complete openings separately, measure each
command and retain pre-/partial-blend models. Stop at any failure;
no general edge-selection API can fix an engine blending timeout.

Actual JUnit time for the mirrored saved-edit case was 2.775 s;
the two-cut case failed after 0.929 s, not comparable durations.
The saved two-cut SolidCraft model independently confirms that
a1.center is a free point with no expression or constraint.
It does not retain the authored through point as an independent
driving point. Verify edited arc geometry before proposing a
generic fix. A two-cut alternative using two explicit 0.5 mm
sketch corner radii with a flat roof also produces valid independent
geometry, but still has four elliptical junction edges at the
crossing. It is not equivalent to the preferred mirrored tool.

## Complete exterior blend passed; sketch mirror alternative

Run 48289989086 on 801bd5b6 passed the full grouped-mouth case,
static and three affected module jobs. Exact command durations
for +Y, -X, -Y, +X are 0.392, 0.437, 0.556 and 0.581 s:
1.966 s total, compared with the previous single 24-edge command
that timed out. The complete model retains four fillets of 7,7,7,8
edge references, including the seam-split roof, lower chamfer
intersections and long sides. All four intermediate volumes passed.
Save/reopen, width and taper edit/restore, closed volume and four
equal-area lower chamfer faces passed. No new public edge selector
or product code was used: the mouth commands are a direct
SolidCraft feasibility probe. The saved model has 18 features.
Runner 72.6 s, backend 32.8 s, case 31.05 s, two CLI launches,
31.1 s session wall. Most of the case is saved replay and
multiple geometry observations, not the four initial fillet calls.

Important correction to the earlier 2D assessment: accepted
`tests/integration/forge/test_mirrored_corner_radius_native.py`
already proves a separate supported path using Sketch.mirror,
four closed touching quadrant curves, and all-profile extrusion
as one body. General standalone polygon Boolean union remains
unsupported, but no such union is required. The earlier conclusion
that 2D reflection needed a new planar Boolean contract was
incomplete. The preferred construction is now one sketch quarter
and three constrained sketch mirror operations, one extrusion,
top fillet and cut. Test it directly; keep the working 3D version
as comparison. Both candidates also edit and restore the
independent corner and roof radii against independent values.

The original ArcTo two-cut case remains in a separate draft
diagnostic module; its failing assertion is not changed. Do not
repeat that known failure while comparing the two mirror methods.

## Decision checkpoint: exact cut boundary and grouped execution

Run 48291224098 passed both mirror constructions including saved width,
taper, corner and roof radius edits. The preceding 48290574054 failure
was a test error: the edited roof normal differed from (0,0,-1) by
less than 5e-12; use the explicit 1e-9 normal tolerance, retaining
the independent volume checks.

An audit of the actual 3D mouth-provenance artifact establishes an
important API distinction: selecting every edge between the original
receiver and tool would select 41 edges, not 29. Twelve are on the
four remaining bottom faces and must not be rounded in this design.
The split chamfer and bottom face names are exact observations but
their textual suffix grammar is not an approved source-lineage
contract. Before product implementation, establish reliable split
face ancestry or an explicitly supported alternative, not a generic
prefix parser or implicit cylinder/cone heuristic.

For discussion only, a named cut with an explicit receiver-side
bottom exclusion could extend the existing operation selector:
```python
with feature("slots"):
    stem = stem - slot
stem = stem.fillet(
    slot_edge_radius_mm,
    edges=Edges.from_operation("slots", exclude_faces=(Faces.BOTTOM,)),
    grouped=True,
)
```
Neither exclude_faces nor grouped is currently public. An alternative
is a direct applied cutter reference, as in the existing pattern
API; this avoids requiring a name and may be preferable. Do not
change Edges.between's current profile/operation or join semantics.
The two decisions (selection and execution grouping) are independent.

Candidate design impact, before any implementation:
- Frontend/IR: bind exactly one applied cut on the receiver, using
  the existing authored receiver-history relation; preserve all
  existing selectors and modifier defaults. Explicitly document
  ownership, exclusions and support boundaries.
- Planner: demand pre-cut operand faces only for selected cuts.
  Existing named modifier and single-edge join plans do not cover
  split cut faces. No extra observations on unrelated models.
- Topology: establish exact current receiver/tool adjacency, exclude
  only requested receiver faces, partition selected edges by actual
  endpoint connections. Endpoint tolerance connects edges only;
  it is not a coordinate-based edge pick.
- Executor: grouped execution must explicitly account for multiple
  native features, re-observe after each mutation, validate remaining
  topology and body ownership, and never retry a failed modification
  on an already changed document. Existing one-command/one-feature
  bookkeeping, operation naming, configuration and suppression
  contracts must not silently change. Keep scope narrow and require
  owner approval before deciding public API.
- Verification: exact chosen edge set, excluded bottom edges,
  component count and intermediate/final geometry; saved edits;
  negative/ambiguous lineage cases and existing selector regression.

Next focused probe removes the axis/midpoint grouping heuristic,
uses live endpoint-connected groups with the existing geometric test
oracle for receiver-side selection, and runs on the 2D and 3D
constructions. Recompute groups after each mutation rather than
assuming initial edge names/indices remain stable. This is feasibility
evidence, not a new selector or a claim that arbitrary cut lineage
has been solved.

### Existing split lineage reuse

Further source audit identifies an already-supported backend rule:
`faces._same_lineage` recognizes an exact source face or its native
split discriminator, used by shell descendant resolution. Do not
invent another parser. Offline replay of the retained 3D trace shows
that every one of the initial 35 post-cut faces matches exactly one
of the pre-cut operand faces by that existing rule. Excluding the
one original BOTTOM face and using existing select_provenance_edges
recovers all 29 intended edges. Across the four prior mouth
mutations, the remaining sets contain 29, 22, 15, and 8 edges and
include every originally selected group. Edge names alone are not
stable identifiers for a stored list across mutations (two names
were reused by different selected edges during the four operations).

Update the probe to use the existing split-lineage rule and
select_provenance_edges; retain the cylindrical/conical receiver
classifier solely as an independent test oracle. Assert the full
41-edge boundary and its 12 excluded bottom edges before blending.
Reject ambiguous origins. This establishes whether reuse suffices
for this restricted immediate cut, not arbitrary history.

Run 48307768773 stopped before CAD on formatting (1.9 s runner);
apply the exact formatter output while incorporating the lineage
audit into the next probe.

### Native 2D mouth evidence and order sensitivity

Run 48308060333, artifact 16287821862: static and three module
checks passed. The 2D sketch construction proves exact initial
lineage: 41 full cut boundary edges, 12 excluded bottom edges,
29 mouth edges partitioned into 7,7,7,8. The provenance selector
matches the independent geometric oracle after both successful
mutations. Initial -X (7 edges, native 0.433 s) and +Y (7 edges,
0.450 s) blends pass independent intermediate volumes. The third
group (+X, 8 edges across the seam) is rejected with SMLib status
1001 trim_leaks. No saved replay attempted. Runner 60.0 s,
backend 14.1 s. Fail-fast prevented the 3D comparison. No
timeout, no partial success claimed as a complete model.

This differs from the earlier successful 3D probe, which placed
the seam-split +X group last and sent the individual group indices
in native index order. Try smaller groups first, with exact names
only for deterministic tie-breaking, and sort live references by
index within the group. That is a feasibility ordering experiment,
not a new universal kernel scheduling rule. Start fresh; never
retry an already mutated failed document. Keep both geometric
oracles and full saved edit tests. If the experiment fails, isolate
the order/kernel dependency before further API design.
