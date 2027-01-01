# P2 / S149–S150 preparation — Geometric relations and connected arcs

Design proposal, not accepted public syntax or qualified behavior.
Maintainer-approved sequence #959; Change 0413 / S147 defines
internal owner-local references. S148 driving-dimension design
is in [p2-sketch-driving-dimensions-s147.md](p2-sketch-driving-dimensions-s147.md).
Do not implement dependent steps before their prerequisites' permanent
qualification and archive. Baseline SolidCraft 0.61.0 at
`4779e45a4dc7e81bded1b43a708281fc55cd3988`.
No catalog code or acceptance is part of this proposal.

## 1. Separate geometric relationships from dimensions and seed geometry

A dimensional relationship has an authored scalar value and unit role.
A geometric relationship has typed references and a geometric meaning,
but no invented scalar value. A seed point is the initial placement
of a solver-controlled source, not a hidden driving constraint.
Keep these distinct in the neutral IR; preserve old explicit-coordinate
authoring without any change. Use S147's existing vertex/curve/center
and local datum addresses. Do not define a separate reference scheme
for each relationship or switch to runtime coordinates.

The production SCPF segment orientation API establishes explicit
horizontal/vertical line intent. SolidCraft also supports two-point
alignment, coincidence, point-on-curve, parallel, perpendicular, equal,
tangent, concentric, midpoint and symmetry. The upstream family is
broader than the initial bounded CBPF proposal. Distinguish shared
connected endpoints (one existing vertex identity) from independent
points that are constrained coincident (two identities and a relation).
Horizontal alignment between points means equal local Y; vertical
alignment means equal local X. Neither means the points coincide.
In particular, aligning an arc center vertically with the origin
must not move the center to the origin.

### Operand contract

| Relationship | Initial valid typed operands | Independent meaning |
| --- | --- | --- |
| horizontal / vertical | One straight curve, or two point-like references (vertex, center, origin) | Line direction along local X/Y, or equal Y/X of points |
| coincident | Two distinct point-like references | Same local coordinates; preserve independent authored identity |
| point_on_curve | Point-like reference and supported line or circular curve | Point lies on curve; distinct from endpoint coincidence |
| parallel / perpendicular | Two distinct straight curves | Zero cross/dot product, respectively; no implicit equal length |
| equal | Two straight curves or two circular curves, compatible kinds | Equal length or radius; not equal centers or orientation |
| tangent | Supported straight/circular or circular/circular pair | Shared tangent direction with explicit branch/connected intent |
| concentric | Two distinct circular curves | Same center; no implicit same radius |

The first S149 scope is horizontal, vertical, coincident, parallel,
perpendicular and equal. Point-on-curve and tangent are needed in
the S150 arc construction review; do not claim all combinations
from the table above. SolidCraft perpendicular also supports a line
normal to a circle or arc. That is a distinct, useful later operand
combination (line through center), not automatically two-line parity.
Midpoint, symmetry, curvature continuity, projected curves and
other reference types must be mapped and scoped rather than inferred.

Proposed immutable constraint record: explicit kind plus ordered
tuple of S147 references. A line-alignment relation has one curve;
a point-alignment relation has two point-like references. Two-operand
symmetrical relations normalize duplicate identity for validation
without replacing authored order in a diagnostic. Point-on-curve
normalizes point versus curve role, not the geometric source.
Use one existing sketch relation owner. No backend command names
or guessed point IDs in the IR. Before adding a relation, validate
scope, compatible roles, distinct operands, supported source families,
and duplicate relation. Preserve existing source and root state when
a known-invalid relation is refused. A solver conflict is not always
decidable at authoring time; report failure and do not accept the
resulting model or substitute different geometry. Do not promise
arbitrary transactional undo across the whole backend model.

## 2. Concrete upstream evidence

| Witness at pinned source | Observed assertions in upstream test |
| --- | --- |
| [horizontal_and_vertical_go_the_way_they_say](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sketch_constraints_tests.rs#L4011-L4047) | With inference disabled, line H/V changes direction, two-point H/V sets equal Y/X. |
| [horizontal_and_vertical_turn_a_line_running_the_other_way_keeping_its_length](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sketch_constraints_tests.rs#L4051-L4086) | Fixed start stays; otherwise turns about midpoint and retains length. |
| [redundant_dimensions_are_refused_driven_ones_measure](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sketch_constraints_tests.rs#L125-L153) | Explicit refusal of redundant H/V, origin coincidence and length give DOF 0; driven dimension follows edited length. |
| [the_same_constraint_twice_adds_nothing](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sketch_constraints_tests.rs#L155-L178) | Same parallel pair reversed/repeated returns original constraint identity; explicit refusal supported. |
| [equal_over_a_list_of_curves_makes_them_all_equal_in_one_step](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sketch_constraints_tests.rs#L2263-L2280) | Four circles follow dimensioned radius independent of order; repeated equality adds nothing. |
| [equal_over_a_list_refuses_bad_lists_and_conflicts_without_changing_the_sketch](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sketch_constraints_tests.rs#L2325-L2340) | Repeated/missing/invalid curve lists and incompatible driving sizes refused atomically in the engine. |
| [a_point_held_on_a_curve_is_named_coincident_as_the_rest_of_the_product_names_it](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sketch_constraints_tests.rs#L2648-L2658) | Engine command coincident accepts point and curve; underlying relation is PointOnCurve. Preserve the semantic distinction in CBPF. |
| [a_three_point_arc_round_the_corner_of_an_l_keeps_its_centre_on_the_corner](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sketch_dimensioned_tests.rs#L108-L125) | Arc center reference coincident with origin, radius 50. |

Source inspection is not execution of CBPF. Use the existing
SketchAlignmentCommand for line/point H/V where equivalent; its
current optional mode and operands already distinguish these forms.
Other relations use explicit typed commands under the same executor.
Do not use the engine's generic nearest-geometry constrainer or infer
relationship kinds from numeric seed positions. Use the observed
curve/point identities; require solved status and appropriate
constraint evidence. For relationships expected to remove freedom,
do not accept a silently redundant result.

## 3. Test-first corpus — generic relationships

| Case | Expected independent result |
| --- | --- |
| C01 | Horizontal line with fixed start (0,0), length 10: endpoint (10,0). |
| C02 | Vertical line with fixed start (0,0), length 10: endpoint (0,10). |
| C03 | Horizontal two-point relation: same Y, different X; no accidental coincidence. |
| C04 | Vertical two-point relation: same X, different Y; no accidental coincidence. |
| C05 | Arc center aligned vertically with origin: center X=0, center Y not forced to zero. |
| C06 | Independently authored coincident endpoints: same coordinates, exact selected identities; no other point chosen. |
| C07 | Already shared connected vertex: duplicate coincidence refused or explicitly defined as no new relation; never add a redundant solver constraint silently. |
| C08 | Two parallel dimensioned lines retain separate lengths 10 and 15 and zero cross product. |
| C09 | Two perpendicular lines retain lengths 10 and 15 and zero dot product. |
| C10 | Equal length pair: one driving length 10→14, both measured lengths follow. |
| C11 | Equal circular radii: one R5→R7, distinct centers and both measured radii follow. |
| C12 | Equality between line and circle, or two centers as curves: typed refusal. |
| C13 | Two different driving circle radii and equality: solver conflict, no accepted invalid geometry. |
| C14 | Duplicate/reversed parallel relation: detect same pair, refuse or defined idempotence; no doubled relation. |
| C15 | Two equal-named contours in one sketch: exact selected source/vertex, controlled backend binds observed opaque IDs. |
| C16 | Foreign sketch reference or generated fillet vertex: refuse before authored relation mutation. |
| C17 | Missing/malformed backend curve/point identity or unsolved reply: no fabricated reference or accepted model. |
| C18 | Point on circle R10: distance from center 10; separate from coincidence with center. |
| C19 | Connected line/arc and arc/arc tangency: independent dot/cross and endpoint checks; branch remains after edit. |
| C20 | Fully constrained closed rectangle with two independent dimensions: exact edited area, one closed extruded body, saved/reopened geometry. |

Use direct IR tests and controlled transport for eligibility, exact
binding and refusal; few measured CAD witnesses for actual solver
behavior. C18–C19 are S150 or later; C20 combines S148/S149.
All cases are proposed and must be reconciled with existing tests
before adding new cases. Do not use the catalog to define the
library's acceptance boundary.

## 4. S150 representative closed crown profile

A generic stepped axisymmetric crown combines existing closed path,
line dimensions, circle/arc radius, center alignment and revolution.
It is an independent library witness inspired by #957, not a special
Star Knob helper. Let stem radius a, head radius b, total height H,
wall height w and crown radius R be independent length parameters.
For the nominal a=14, b=22, H=35, w=16, R=130 mm, the source
section has six connected vertices in local XZ.

Seed-only example points (not driving coordinate expressions):
(0,0), (14,0), (14,17), (22,17), (22,33), (0,35).
Use a minor arc from rim to apex with a plausible through seed near
(11,34.5); that point is not an engineering dimension. The closed
path returns along the axis. Explicitly select the convex crown
branch (center below apex, rim below apex). No sqrt expressions in
the authored model.

### Independent degrees of freedom

Six shared planar points have twelve coordinate freedoms; one
circular arc through the two connected endpoints adds one geometric
freedom, giving thirteen for an ideal nondegenerate section. This
is a design count, not the engine's measured DOF (which may represent
auxiliary points or constraints differently).

| Driving relationship | Removed freedoms |
| --- | ---: |
| Bottom axis point coincident with sketch origin | 2 |
| Bottom and shoulder straight segments horizontal | 2 |
| Stem, outer wall and closing axis straight segments vertical | 3 |
| Bottom length a | 1 |
| Rim radial coordinate b relative to origin | 1 |
| Wall length w | 1 |
| Closing axis length H | 1 |
| Crown radius R | 1 |
| Arc center vertically aligned with origin | 1 |
| Total | 13 |

The shoulder length is derived from b−a, not another independent
dimension. The rim and shoulder heights are solved from radius,
center alignment and wall height. The apex height is set by the
closing axis; the center height is not an authored input. Never
fix the through seed or prescribe both endpoint heights in addition
to radius and center alignment. The closing axis and center relation
give the needed radial symmetry without a manually calculated arc.

An explicit independent point coordinate dimension (b) is needed
for this witness; if S148 initially implements only curve sizes,
scope the signed point-coordinate extension in S149/S150 rather than
hiding it in a special formula. Production SCPF already has
SketchCoordinateDimensionIR for signed local point coordinates.

### Analytical oracle (verification only)

For R>b>0 and H>w+sag, define q=sqrt(R²−b²), sag=R−q.
Then z_rim=H−sag, z_shoulder=z_rim−w,
center=(0,H−R) and the volume after revolving about Axis.Z is:

```text
V = pi*a²*z_shoulder + pi*b²*w + pi*sag²*(R-sag/3)
```

The last term is the spherical cap volume. This formula belongs
only to independent verification, never to the model's authoring
or backend geometry implementation.

| R | b | H | w | Center Z | Rim Z | Shoulder Z | Volume mm³ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 130 | 22 | 35 | 16 | -95 | 33.124939024 | 17.124939024 | 36302.207523038 |
| 100 | 22 | 35 | 16 | -65 | 32.549987186 | 16.549987186 | 36389.544125075 |
| 160 | 22 | 35 | 16 | -125 | 33.480282685 | 17.480282685 | 36249.241610585 |
| 130 | 24 | 35 | 16 | -95 | 32.765410029 | 16.765410029 | 41303.907121196 |
| 130 | 20 | 35 | 16 | -95 | 33.452325787 | 17.452325787 | 31826.873725110 |
| 100 | 24 | 35 | 16 | -65 | 32.077288796 | 16.077288796 | 41510.022428071 |
| 130 | 22 | 36 | 17 | -94 | 34.124939024 | 17.124939024 | 37822.738367375 |

Require actual driving radius, local center X=0, exact end
stations and declared wall/axis sizes, convex arc branch, one
closed revolved body and independent volume. Save, edit R and b
independently and together, reopen the edited state, restore and
compare with fresh build. Also vary height and wall independently.
Use dimensional tolerance 0.0001 mm and volume tolerance 0.05 mm³,
with no tolerance relaxation for solver failures. Reject R<=b
for this particular convex-minor crown construction and invalid
height combinations through the appropriate generic geometry/
constraint validation boundary; not a new global rule for all arcs.

The numerical values above were calculated independently, not
observed from SolidCraft. Actual sketch solve, parameter replay
and geometry remain the S150 verification obligation. Later S151–S153
cover broader composition, transformations, references and integrated
regressions; no one-off consumer workaround or catalog migration.

## 5. S149 implementation preparation against S148

Reviewed candidate `3b17ff9e1ea82fac27b2fe97a8f5fed266ba8fb0`.
S148 Ready qualification 48993050066 passed. Permanent acceptance is
separate. This section refines the test and design proposal only.

- The existing dimension binder assumes a curve source and indexes a
  boundary even for a datum. Handle the local origin explicitly before
  indexing; no invented curve or coordinate reference. Use the existing
  observed arc endpoint mapping for vertex operands.
- A related sketch currently requires nonempty anchors and dimensions.
  An origin coincidence may replace an explicit fixed point, and a
  purely geometric relation set need not contain a dimension. Review
  these invariants and execute only nonempty groups. Preserve the S148
  serialized representation and existing coordinate-driven behavior.
- For the related path, explicitly request `if_redundant: refuse` on
  geometric constraints. The existing polygon alignment command keeps
  its current payload. Pair commands use `a` and `b`; H/V uses
  `line` or `points` and the explicit `mode`. Do not use the
  inference-based constrainer. Require a new constraint identity,
  solved status, and nonnegative remaining freedom, then verify the
  final fully constrained sketch independently.
- Preserve the current seed source boundary: one open straight chain
  or a tuple of circles and unrounded closed contours. Independent
  open chains, generated vertices, and other source families are not
  automatically added by this checkpoint.

### Bounded measured witnesses

The following values are independently calculated test expectations,
not executed SolidCraft results. All coordinates are local sketch
millimeters. Use deliberately skewed but nondegenerate numeric seeds
and check the intended solution branch.

| Witness | Declared relationships | Expected result and edit |
| --- | --- | --- |
| Open chain, three lines | Fixed start (0,0), first horizontal, second perpendicular to first, third parallel to first, lengths 10/15/20 | (10,0), (10,15), (30,15); first length 12 moves the vertices to (12,0), (12,15), (32,15). |
| Open chain, two lines | First vertex at origin by coincidence, first line horizontal, second perpendicular, one length 10 and equal lines | Endpoints (10,0), (10,10); length 14 gives (14,0), (14,14). No extra fixed point. |
| Two-point alignment | Fixed start, first line horizontal and length 10, second length 13, final vertex vertically aligned with initial vertex | Final point (0, sqrt(69)) = (0,8.306623862918075); distinct from origin. Swap axes for horizontal point alignment. |
| Two disjoint circles | Both centers fixed, e.g. (0,0) and (30,0), one driving radius and equal relationship | Both radii 5→7; both areas 78.53981633974483→153.93804002589985 mm²; centers remain distinct. |
| Two concentric circles | First center fixed, distinct second center seed, coincidence of the two center references, independent radii 5 and 10 | Both centers coincide, radii remain distinct, one annular region after solve; check 5π(10²−5²) for depth 5 if extruded. |
| Arc/chord closed profile | Fixed apex (0,35), center vertically aligned with origin, radius and clockwise quarter sweep; choose the center-below branch | Center (0,-95) at R130 and (0,-65) at R100. Right endpoint (130,-95)→(100,-65); independent segment volume for depth 5 is 24116.14480708438→14269.908169872413 mm³. |
| Closed rectangle | Fixed first vertex, four independent line H/V relations, width and height | Width/height 10/15→12/17; volume 750→1020 mm³ at depth 5. |

The rectangular witness has eight vertex coordinate freedoms; the
fixed vertex removes two, the four H/V relations remove four, and
two independent side lengths remove the final two. An independent
linear equation rank check gives rank 8 for this nondegenerate
oriented branch. Do not drop a valid fourth H/V relation or add
an unnecessary parallel relation. Verify actual engine freedom
separately. For the circle and arc witnesses, measure actual
coordinates and curve identities, not just command success.

Retain the C06–C17 negative cases: distinct versus already shared
points, invalid curve types, duplicate/reversed pairs, incompatible
driving values, missing backend identities, and solver conflict.
Use direct IR tests and controlled responses before the measured
witnesses. Save and reopen edited geometry; do not broaden the
public API on the basis of these proposed tests alone.

## 6. S150 point-coordinate dimension risk

The crown witness requires a driving radial coordinate rather than
a calculated endpoint. The pinned SolidCraft schema
[SketchDimensionParams](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/schema/sketch_dimension.rs)
accepts two point references, type horizontal (distance_x) or vertical
(distance_y), a length expression, and scale_sketch false. For the
positive crown radius coordinate use origin and the exact rim vertex.

Do not directly reuse S148's signed measurement equality for all
point-coordinate cases. The pinned upstream
[negative_distance_dimension_flips_to_the_opposite_side](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sketch_constraints_tests.rs#L2789-L2842)
test shows that a requested -10 mm horizontal coordinate can report
a positive measured 10 mm and expression "10 mm", with the point
actually at x=-10. A negative expression "-w" can be stored as
"-(-w)". Editing a dimension to another negative value can flip its
side. These are upstream source observations, not CBPF replay evidence.

Consequently, a future signed coordinate contract needs a separate
decision on signed point position versus sided magnitude, including
edits across zero, expression preservation, and exact reference
order. Test positive creation and positive parameter edit, negative
literal, negative expression, zero, sign-changing edits and reopen
independently. Do not claim arbitrary signed coordinate behavior
from a positive crown test. Keep that extension within its own
approved scope; do not silently loosen S148 validation or change
the existing public API.

## 7. Coincidence result contract correction

The pinned
[CoincidentMade schema](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/schema/sketch.rs#L585-L629)
and
[command implementation](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sketch.rs#L4255-L4409)
show an important exception to the preceding single-constraint reply
rule: coincidence between two eligible curve points can merge the
actual points and return a surviving point ID rather than a constraint
ID. The authored references and curve IDs must remain distinguishable;
the engine point IDs need not remain distinct. The source also shows
that fixed or otherwise protected points are not eligible for merging.

For S149, accept only the two explicitly verified point-point outcomes:
a newly added nonredundant Coincident constraint, or a new point merge
with a nonempty surviving ID, solved status and independently observed
alias convergence. A reply with `existing: true`, a reused constraint,
a missing ID, or a multi-constraint circle coincidence is not proof of
a new declared point relationship. The latter is out of this operand
scope. In particular `if_redundant: refuse` is insufficient by itself:
some existing-point paths return before the ordinary redundancy check.
Track actual aliases through later dimensions and constraints; use
the curve-member reference rather than a removed point ID. Verify a
decrease of two degrees of freedom for independent point coincidence
where the witness requires it, and reject degeneracy.

Add two controlled response cases for Added and Merged, and negative
cases for Existing, malformed merge identity and unexpected multi-
constraint response. Use a fixed-center circle pair for the explicit
constraint witness. For the merge witness, use two unanchored circle
centers with different seed positions and radii, apply the coincidence
before later positioning or anchoring consumes freedom, then qualify
the exact binding and final fully constrained state. If execution
ordering cannot support this without changing the approved contract,
record the narrower accepted scope rather than accepting an unverified
merge. Source inspection does not prove that the CBPF route has executed
either outcome.

For Equal, use the two-operand command form: the pinned schema explicitly
ignores `if_redundant` for the list form. Retain the pair-only initial
scope and require one new constraint rather than an arbitrary list.


## 8. S150 implementation boundary after S149 candidate review

Preparation only; do not start dependent software before S149 permanent
qualification and archive. S149 candidate `d0adbbb2` uses one shared
relation record with anchors, geometric constraints and typed dimensions.
The executor applies these in that order. A positive point-coordinate
dimension can reuse that owner and exact curve-member endpoint binding;
it does not need a separate sketch executor.

For the initial crown witness the radial coordinate is an explicitly
positive local-X dimension measured from origin to the outer-wall/arc
vertex. It is not the arc's radius and must remain independent of it.
The other four scalar dimensions are the stem radius (bottom line
length), wall height, total height (closing axis length) and crown radius.
The vertical center alignment is a geometric constraint, with no scalar
value. Origin coincidence locates the bottom-axis vertex; the other
vertices remain numeric seeds. The existing standard XZ plane and
principal Z revolution must be used without a consumer-specific helper.

The verification should distinguish the intended convex branch from
other valid circle solutions. At nominal parameters require the center
below the apex, right endpoint below apex and above shoulder, positive
stem/head radii and an outward convex minor arc. Check arc geometry
and exact directed closing-axis endpoints, as well as solid volume.
For an independent numeric oracle use the stable form
`sag = b*b / (R + sqrt(R*R - b*b))` in the verification only. This avoids
subtractive cancellation when the crown is shallow. The original model
construction must not compute the arc's center or endpoint from that
formula.

A generic point dimension needs its own typed target/role validation:
origin and one original point reference in the initial slice, local
horizontal or vertical component, length unit metadata, and a distinct
duplicate key per point and axis. Reject curve operands and generated
vertices. Treat sign/zero semantics as an explicit qualification
boundary rather than asserting that the magnitude response proves a
signed coordinate. Independent geometry must agree with the requested
position after the edit. Do not silently normalize a signed expression
or reuse the driving-size positive-domain check for broader coordinates.

Before public syntax or further generalization, review the actual
parameter-expression and dimension-response behavior. A positive
coordinate alone does not establish support for arbitrary signed values,
crossing zero, relative dimensions, rotated planes or projection.


## 9. S150 implementation plan against qualified S149 geometry

S149 candidate d0adbbb2 passed Ready run 48996516615. Additional
negative and geometry-only acceptance tests are being evaluated before
permanent integration. This is design preparation only.

### Production SCPF comparison

Read the renamed repository `brainboxemb/lib.py.cad.scpf` at
`127bfc01a03abe3e3590b6366e44162e8a2c846e`, not the former repository
name. The production
[coordinate IR](https://github.com/brainboxemb/lib.py.cad.scpf/blob/127bfc01a03abe3e3590b6366e44162e8a2c846e/cadlib/src/scpf/ir/sketch.py#L130-L150)
defines an indexed point, x/y axis and finite signed scalar. Its
[SolidCraft translation](https://github.com/brainboxemb/lib.py.cad.scpf/blob/127bfc01a03abe3e3590b6366e44162e8a2c846e/cadlib/src/scpf/backends/solidcraft/sketch.py#L379-L397)
requires every coordinate and rejects mixing coordinate dimensions
with geometric constraints or length dimensions. It returns the authored
point positions. The mixed solver-controlled contract needed for the
crown is therefore an extension, not demonstrated production parity.

The pinned SolidCraft implementation constructs DistanceX/DistanceY
from two point references and their absolute coordinate difference
([sketch.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sketch.rs#L5526-L5537)).
Both report LinearDimension. Use exact point coordinates and the
dimension's expression/parameter/solve evidence to distinguish the
requested sign from the reported magnitude. Do not infer this from
the unit or kind.

### Neutral IR and backend boundary

Proposed internal record SketchCoordinateDimensionIR with target
SketchReferenceIR, axis x/y and a scalar value in mm. It belongs to
the existing SketchDimensionsIR.dimensions tuple. The origin is
implicit for this initial coordinate form; do not introduce a second
point graph or runtime registry. Its serialized kind is coordinate
with explicit axis; existing size/angle wire records stay unchanged.
Use a duplicate key comprising target, coordinate kind and axis.
For initial implementation, qualify a strictly positive coordinate
with an independently verified positive side; explicitly reject
unqualified sign/zero cases rather than accidentally accepting
a magnitude in place of a signed coordinate. A later signed scope
must demonstrate crossing-zero semantics or retain a clearly
documented limitation. No public spelling is approved here.

Keep the existing single-curve dimension command unchanged for
size and angle operations. Introduce a typed point-coordinate command
with entities [origin, observed point alias], explicit horizontal
or vertical kind, value and scale_sketch false. Validate the response
through shared evidence where equivalent, but require actual solved
point coordinates before claiming position acceptance. The initial
seed side does not authorize an arbitrary signed edit. Reuse the
existing arc endpoint mapping; never select a vertex by proximity.

### Acceptance test inventory

| ID | Layer | Required result |
| --- | --- | --- |
| P01 | IR | Positive X coordinate preserves target, axis and expression. |
| P02 | IR | Positive Y coordinate preserves target, axis and expression. |
| P03 | IR | Same point may have independent X and Y coordinates. |
| P04 | IR | Duplicate coordinate for same point and axis refused. |
| P05 | IR | Curve, axis or origin target refused for the initial vertex form. |
| P06 | IR | Boolean, nonfinite and unqualified signed/zero scalar refused. |
| P07 | IR | Foreign source or generated member rejected by exact reference validation. |
| P08 | IR | Parameter discovery retains length role; incompatible angular reuse refused. |
| P09 | IR | Existing curve-dimension-only payload remains unchanged. |
| P10 | Controlled binding | X/Y produce distinct explicit requests using observed endpoint alias. |
| P11 | Controlled binding | Reversed arc endpoint maps to correct point, not canonical arc start. |
| P12 | Controlled reply | Missing parameter, wrong kind/unit, driven or redundant result refused. |
| P13 | Controlled reply | Wrong magnitude or lost expression refused. |
| P14 | Controlled observation | Positive measured magnitude with negative point coordinate refused. |
| P15 | SolidCraft | Skewed open chain constrained to positive endpoint X and Y, independently edit both and reopen. |
| P16 | SolidCraft | Connected arc: center alignment, driving radius and independent rim X; verify endpoint and convex branch. |
| P17 | SolidCraft | Full XZ stepped crown revolved around principal Z; compare all stations and volume. |
| P18 | SolidCraft | Edit R, b, H, w and a independently; compare combined edits, restore, reopen and fresh build. |
| P19 | SolidCraft | Impossible crown geometry produces failure, not accepted substituted geometry. |
| P20 | Compatibility | Legacy circle, signed sweep, geometric-only and rectangle witnesses remain green. |

P15 must not use a fixed endpoint for a coordinate being driven.
For example: anchor (0,0), first line horizontal with length 5,
second line endpoint at (12,8), explicit X and Y. The independent
second line length is sqrt(7²+8²). Editing X to 14 and Y to 6 gives
sqrt(9²+6²), with the first line unchanged. This witness isolates
coordinate solving from arc and revolve complexity.

For P17, CBPF's standard XZ frame is local X along world X, local
Y along world Z, and normal along negative world Y. The neutral
RevolveIR already accepts an internal coplanar principal axis line:
origin (0,0,0), direction (0,0,1). No new frontend AxisLine use or
new revolve implementation is needed. Verify one closed body,
positive height and volume from the independent cap formula.

Tangent and point-on-curve remain separate arc-relationship work
within the S150 plan. A crown solved with radius and alignment
does not qualify tangent. Review and test connected tangent operands
explicitly without silently widening S149 pair semantics.


## 10. S150 connected tangent and point-on-curve witnesses

The pinned
[TangentMade](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/schema/sketch.rs#L559-L579)
contract distinguishes two-curve tangency from an endpoint command
that may create several constraints. Use the two-curve form only
for the initial connected line/arc and arc/arc cases. The authored
contour already shares its joint vertex. Do not send an endpoint
tangent form to recreate coincidence or accept arbitrary multiple
constraint replies. The upstream
[repeated tangent test](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sketch_constraints_tests.rs#L183-L200)
shows one constraint for a distinct curve pair, with repeated
calls reporting the original as redundant.

For a connected tangent relation, independently measure the common
endpoint, the two curve directions at that point, and the intended
oriented branch. For line/arc use the dot product between line
direction and the radius to the shared endpoint. For arc/arc use
parallel radial vectors and check directed tangent continuity;
collinear radius vectors alone are not sufficient to distinguish
a reversed or cusped branch. Exact shared authored vertex identity
is part of the operand contract, not proximity inference.

### T01 — Tangent rounded end

Closed section with bottom A(0,0) to B(L,0), semicircle to
C(L,2R), top to D(0,2R), then vertical closing side. Seed near
L10/R5 with a deliberately skewed right arc and top line.
Anchor A; bottom/top H, closing side V; two tangent relations
at B and C; bottom length L and arc radius R. Ideal count:
four vertices (8) plus one arc freedom = 9, removed by 2+3+2+2.
No authored height expression, sweep dimension or fixed arc center.

Independent solution: center (L,R), both shared endpoint radii
vertical, arc bulges to positive X. Area is 2RL + πR²/2.
At L10/R5/depth5 volume is 696.349540849 mm³. At R7 it is
1084.845100065 mm³. At L12/R7 it is 1224.845100065 mm³.
Check each parameter independently, combined edit and reopen.

### T02 — Two opposite-curvature tangent arcs

Use four authored vertices with nominal A(0,0), B(10,10),
C(16,16), D(16,0). Arc AB has center (0,10), radius R1=10,
and turns counterclockwise from A to B; arc BC has center
(16,10), radius R2=6, turns clockwise from B to C. Close with
straight CD and DA. The arcs share B and have the same directed
upward tangent there, despite opposite curvature signs.

Anchor A; DA horizontal; CD vertical; first center vertically
aligned with origin; centers horizontally aligned; second center
vertically aligned with C; explicit AB/BC tangent; independent
radii R1/R2. Ideal freedom count is 4×2+2=10, removed by
2+2+3+1+2. Use nondegenerate numeric seeds near this solution,
not calculated parameter expressions. Independently expect
B=(R1,R1), C=(R1+R2,R1+R2), D=(R1+R2,0), both centers at Y=R1.
Area is R1²(1−π/4)+R1 R2+πR2²/4, so volume at depth5
is 548.672587713 mm³ for R1=10,R2=6 and 885.840734641 mm³
for R1=12,R2=8. Verify exact curve IDs, both directed sweeps,
center alignment, joint tangency and saved parameter edits.
If the solver cannot retain the branch, do not adjust the oracle
or claim arbitrary arc/arc tangency from T01.

### T03 — Point on circle, not coincident centers

Two independent circular sources. Anchor first center at origin;
place second seed center near (10,0). Constrain that center
horizontally with the first and explicitly point-on-first-circle.
Drive first radius R10 and second r2 independently. Ideal six
freedoms removed by 2+1+1+2. Expected second center (R,0),
first center remains origin, both radii independent. Edit R to
12 and r to 3, then reopen. Inspect sketch geometry rather than
assuming a single material region for intersecting circles.

Point-on-curve is a distinct typed point/curve relationship, even
though the pinned SolidCraft command is coincident with one point
and one curve. Never pass two round curves to that command:
it would request both concentric and equal, changing intent.
Require explicit new PointOnCurve constraint evidence and reject
a shared-point or multi-constraint reply for this form.

### Negative and compatibility cases

Refuse line/line tangent, duplicate/reversed tangent pair, same
curve twice, disconnected curve pair in the connected-only scope,
invalid generated endpoint, point-on-curve with two point or two
curve operands, and conflict with independently fixed incompatible
geometry. Preserve S149 coincidence meaning. Use controlled exact
command and reply tests before the three measured witnesses.
These are independently calculated proposals, not executed CBPF
results or public API approval.


## 11. Exact observation of point references

The pinned
[SketchInspected and CurveShape schemas](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/schema/inspect.rs#L1718-L1865)
expose both curve-member point IDs (start, end, center) and
the points array with ID and local at coordinates. The
[inspection implementation](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/inspect.rs#L510-L533)
reads those IDs from the actual sketch point records, rather than
reconstructing names from numeric position.

For S150 point-coordinate verification, resolve the authored vertex
to its already bound curve-member alias; inspect that exact curve ID
and member field, then resolve the returned point ID against the
unique points array entry. Require the local at coordinate and
curve-member _at coordinate to agree, finite numeric values, and
the requested coordinate component on the intended positive side.
Do not use world coordinates for local dimensions. Verify the
final solve, not just the intermediate dimension response: later
dimensions may move the point while preserving a distance magnitude.
S148 arc order mapping is used when binding; inspect the actual
point identity rather than matching by proximity after solve.

This also gives the evidence needed for a future qualified point
merge. The surviving point ID returned by a new Coincident merge
must equal both observed member point IDs, with curve identities
unchanged and two freedoms removed in the independent witness.
No such merge is accepted by S149. Do not mix this follow-up
into S150 unless needed and explicitly scoped.

A saved positive point coordinate may be edited externally to an
unqualified sign; an initial positive creation test does not qualify
that edit. Distinguish the CBPF build/parameter-edit contract from
arbitrary later changes in SolidCraft. Verify supported parameter
edits through both measured geometry and retained expression; avoid
claiming sign-crossing behavior or weakening existing response checks.


## 12. Concrete implementation seams for S150

The S149 executor already calls bind_dimensions before geometric
constraints and driving dimensions, then inspects the finished sketch
and requires zero DOF, no failing constraints and exact curve
inventory. Keep that execution owner. The new point coordinate does
not need an additional model-building path.

- Extend the existing dimension union with a point-coordinate record
  whose value field carries unit_role mm, just as size dimensions do.
  Existing parameter discovery walks dataclass fields and their unit
  metadata. Do not separately register derived dimension parameters.
- Keep the existing curve command wire format. A point command carries
  the bound point alias, explicit axis and scalar; its entity list is
  origin plus the exact point. A small union of bound dimension command
  types keeps the existing typed executor loop and common response checks.
- Resolve a coordinate target through the current owner-local binding.
  To check the finished geometry, use the exact bound curve ID and
  member role (start/end/center), retrieve that member's point ID from
  the inspected curve, and match the unique point record by ID. Compare
  the local coordinate and member _at coordinate, not world placement.
  Reject missing/ambiguous IDs, unsupported member roles, malformed
  coordinates and a positive magnitude on the wrong side.
- The scalar has one initial finite positive domain in the first
  coordinate witness; document that supported saved edits must remain
  on the qualified positive branch. Arbitrary external SolidCraft
  sign-crossing edits are not claimed. A later signed coordinate scope
  must test expression normalization, initial negative side, zero and
  both edit directions. Do not silently convert a signed expression
  to abs(value) in the neutral IR.
- Add point-coordinate and connected arc constraint verification under
  the existing sketch specification and verification owners. Keep
  TEST-SKDIM/TEST-SKREL evidence and old cases unchanged. Use the existing
  primary adapter sketch test file or a correctly registered new module;
  do not create an alternate test framework.
- First qualify simple line coordinates and the closed crown witness.
  Then tangent and point-on-curve within the bounded S150 scope. If a
  case exposes an independent architecture or unsupported solver
  requirement, record the limit and seek the normal decision before
  expanding the contract.

This is an implementation plan, not completed software. S149 permanent
qualification and exact snapshot must be verified before the first
dependent code commit.


## 13. Crown oracle cross-check and domain clarification

Independently evaluated the stable sag formula against all previous
numeric expectations. Additional independent single-parameter cases
(a=14, b=22, R=130, H=35, w=16 nominal, all mm):

| Changed parameter | Center height | Rim height | Shoulder height | Volume mm³ |
| --- | ---: | ---: | ---: | ---: |
| H=36 only | -94 | 34.124939024 | 18.124939024 | 36917.959683141 |
| w=17 only | -95 | 33.124939024 | 16.124939024 | 37206.986207271 |
| a=12 only | -95 | 33.124939024 | 17.124939024 | 33504.629226166 |

The previously listed combined H36/w17 expectation is
37822.738367375 mm³, and the T01/T02 volumes were independently
recomputed with the formulas in section 10. These are mathematical
oracles, not executed SolidCraft measurements.

For the negative solver witness use R<b (e.g. R20 and b22): the
required radial coordinate exceeds the circle radius with its center
on the axis, so no real solution can satisfy all the declared
relationships. R=b is geometrically a quarter-circle boundary case,
not inherently impossible; the test's smooth shallow-crown domain
R>b does not justify a universal rejection of R=b. Likewise a shoulder
below the base violates this particular intended section, not the
generic validity of all arcs. Preserve general solver semantics and
test the intended closed-profile geometry; no consumer-specific
validation rule should be added to the library.
