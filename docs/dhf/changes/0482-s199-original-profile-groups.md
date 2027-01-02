# Change 0482 — S0199 selection of original sketch profiles

| Item | Definition |
| --- | --- |
| Change category | Public API extension and SolidCraft adapter changes |
| Objective | Select extrusion rims and intersections using the sketch geometry that created them |
| Accepted baseline | S0198, [snapshot ca1e2b131](https://github.com/brainboxemb/lib.py.cad.cbpf/tree/ca1e2b131) |
| Development baseline | `8655ec500f89c4fd953978e3e43c6bcc6365856c` |
| CAD system | SolidCraft 0.79.0 (consumer diagnostic) |
| Change request | [#1205](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/1205) |
| Consumer | [Split Clamp Block, catalog PR #693](https://github.com/brainboxemb/catalog.cad.cbpf/pull/693) |
| Implementation | [PR #1212](https://github.com/brainboxemb/lib.py.cad.cbpf/pull/1212), Draft |
| Decision | Functional/API review pending; implementation and diagnostic evidence do not imply maintainer approval |

This document defines the intended change from S0198. The examples describe
the current proposed API, not an accepted release. Review the intended
selection behavior and API before closing the step.

## 1. Existing situation

### 1.1 Model authoring problem

A designer draws the outside of a part and one or more openings in a
sketch. After extrusion, the designer wants to round the outside edges,
round the openings separately or round the edge where an opening meets
the outside wall. Other operations may already have changed the body.

Selecting a point on each intended edge makes the model depend on
dimensions and on the number of edges. A larger bore, longer extrusion
or a cut through the outer wall can move or split these edges. Selecting
a complete end face instead of a specific contour includes unrelated
opening rims.

CBPF already has named segment selectors, face selectors and named
operation selectors. S0198 can identify the exposed end rims of a named
join. S0197 can select an original cut rim and its mirrored copies.
Neither addresses the original entities of a sketch containing several
contours. Existing named profile selection requires a suitable named path
and does not cover the clamp's multi-entity extrusion through its
subsequent feature mirrors.

### 1.2 Consumer problem

The Split Clamp Block has a 140 × 140 mm rounded outside profile
(R20), a Ø90 mm bore and an 8 mm opening to the bottom. The selected
material region is extruded 100 mm in both directions. The pad, ribs,
blind holes and seams are applied before the finishing operations.

The author needs to distinguish the outside rims from the bore rims,
the two longitudinal slit edges, and the exposed groove lips. The
original sketch contains a rounded rectangle, a circle and a rectangle;
it must not be redrawn as a single path just to enable edge selection.

| Finishing operation | Radius | Required selection | Step |
| --- | ---: | --- | --- |
| Outside front and back | 8 mm | Surviving outside contour rims, excluding bore and slit rims | S0199 |
| Slit | 2 mm | Two longitudinal edges where slit meets outside | S0199 |
| Bore | 2 mm | Front and back entrances of the large bore | S0199 |
| Raised pad | 1.5 mm | Exposed upper rim, not the attachment to the block | S0198 |
| Three ribs | 1.99 mm | Six exposed rib ends | S0198 |
| Blind holes | 1 mm | Eight original and mirrored entrances, not floors | S0197 |
| U groove and wrap seams | 1 mm | Exterior lips, not groove floors or internal wall edges | S0199, with explicit tangent propagation |

S0196 supplies the earlier topology support used by the later selectors.
S0199 is not a new pattern or mirror API. It completes the remaining
original-contour selection needs of this consumer. The table does not
approve any still-provisional catalog dimension.

### 1.3 Existing and proposed behavior

| Operation | S0198 | Proposed S0199 |
| --- | --- | --- |
| Select rims of a supported named path | Existing named segment selection | Preserve |
| Select the rims of one entity in a multi-entity sketch | No direct entity reference | Select by the original entity |
| Select only one extrusion end | Existing named profile side option | Same option for original entity references |
| Select the shared side edge of two original sketch entities | No direct entity-pair selection | Extend `Edges.between` |
| Select an exterior wall/groove lip | Named segment alone is not sufficient for this receiver | Combine original entity and applied cut segment |
| Select original and mirrored cut entrances | Available with `include_repeated=True` | Preserve |
| Select exposed caps of a named join | Available in S0198 | Preserve |
| Select edges by coordinate | Available | Preserve, but not a fallback for these selectors |

## 2. Proposed public API

### 2.1 Methods and references

Reuse the existing `Edges` selection vocabulary. The candidate adds
a read-only property to `Shape2D` and extends two existing methods.
The following signatures show the affected parameters; the reference
types describe the implementation and need not be imported by authors.

```python
# Shape2D
@property
def profile(self) -> ProfileReference: ...

# Edges
@classmethod
def from_profile(
    cls,
    *names: str | SegmentReference | ProfileReference,
    sides: Literal["both", "top", "bottom"] = "both",
) -> Edges: ...

@classmethod
def between(
    cls,
    first: str | Faces | ProfileReference | SegmentReference,
    second: str | Faces | ProfileReference | SegmentReference,
    *,
    faces: tuple[Faces, Faces] | None = None,
) -> Edges: ...
```

A profile reference denotes the original authored sketch entity, not
a copy of its geometry. A named segment denotes a selected part of a
path. Two entities with equal dimensions must not be interchangeable.
The reference is resolved against the body on which the modifier is
applied. There is no global lookup by geometry or by an edge number.

**API decision for review:** the implementation currently requires
`bore.profile` rather than accepting `bore` directly. The former
makes a whole-contour reference explicit and is comparable with named
segment references. The latter is shorter and could be more consistent
with object-based source selection elsewhere in CBPF. The exact
public choice has not been approved; compare both forms before
acceptance. This document does not add direct Shape2D operands to
the scope or claim they already work.

Existing string selectors and existing face-pair forms retain their
meaning. Do not mix strings or cardinal face operands with the new
reference-pair form. Multiple original references may be supplied to
the proposed profile selector; selection composition with `+`
remains available. The combinations accepted by the final API must
be stated explicitly rather than inferred from the type annotation.

### 2.2 Select the bore or outside contour

The following complete base example selects the material outside the
circle by an interior point. Region selection and edge selection are
separate operations.

```python
from cbpf import Circle2D, Edges, RoundedRectangle2D, Sketch

diameter_mm = 20
with Sketch("Plate profile") as sketch:
    outer = RoundedRectangle2D(80, 60, radius=5)
    bore = Circle2D(d=diameter_mm)

plate = sketch.extrude(10, profiles=[(30, 0)], name="Plate")

model = plate.fillet(1, edges=Edges.from_profile(bore.profile))
```

Expected: one closed plate with two rounded bore entrances. The
outside remains sharp. The diameter remains editable.

The following are alternative continuations of the same unmodified
plate, not successive operations:

```python
# Round only the upper bore entrance.
model = plate.fillet(
    1, edges=Edges.from_profile(bore.profile, sides="top")
)

# Round only the lower bore entrance.
model = plate.fillet(
    1, edges=Edges.from_profile(bore.profile, sides="bottom")
)

# Round the outer perimeter at both ends, not the bore.
model = plate.fillet(
    1, edges=Edges.from_profile(outer.profile)
)
```

For a profile made of several curves, select surviving edges from all
curves of that entity. Where later operations split a curve into
multiple edges, the selection must not silently omit one or substitute
an edge from a different contour. Consumed edges are not recreated.

### 2.3 Select one or both extrusion ends

Top and bottom refer to the original sketch normal, not global Z or
the direction of a negative extrusion. For an XY sketch at Z = 0 the
following gives the expected cap positions in millimeters.

| Extrusion arguments | Bottom cap | Top cap |
| --- | ---: | ---: |
| `10` | 0 | 10 |
| `-10` | -10 | 0 |
| `10, dir=Direction.BOTH` | -5 | 5 |
| `(-3, 7)` | -3 | 7 |

`sides="both"` selects both surviving ends; the other two values
select only the stated end. A one-sided extrusion still has two ends.
A profile drawn on XZ or YZ must use its own sketch normal. Changing
the extent must not swap the selected end.

### 2.4 Select shared side edges

A slit through a plate edge produces two longitudinal intersections
between the outside wall and the slit walls.

```python
from cbpf import Close, Edges, LineTo, Path2D, Rectangle2D, Sketch, Start

with Sketch("Open profile") as sketch:
    outer = Rectangle2D(80, 60)
    slit = Path2D([
        Start(-5, -40),
        LineTo(5, -40, name="bottom"),
        LineTo(5, -20, name="right"),
        LineTo(-5, -20, name="top"),
        Close(name="left"),
    ])

plate = sketch.extrude(10, profiles=[(30, 0)], name="Plate")
model = plate.fillet(1, edges=Edges.between(outer.profile, slit.profile))
```

Expected: two 10 mm longitudinal edges receive R1. The top and bottom
outlines and the two inner slit corners are not separately selected.

Alternatively, round only the intersection with the right slit wall:

```python
model = plate.fillet(
    1, edges=Edges.between(outer.profile, slit.segments["right"])
)
```

Expected: one longitudinal edge receives R1; the left intersection
remains sharp. The same selection rule applies between an original
outer profile and a named segment of a later directly applied sketch
cut, provided the generated surfaces actually meet.

### 2.5 Complete consumer usage

The diagnostic clamp stores the references when creating its sketches
and names the pad, rib and hole applications using the existing
`feature` context. After all modeling operations, its finishing order
is as follows (the variables below refer to the original authored
entities or segments; this is an excerpt, not a standalone model).

```python
body = body.fillet(
    8, edges=Edges.from_profile(outer.profile), tangent_chain=True
)
body = body.fillet(
    2, edges=Edges.between(outer.profile, slit.profile), tangent_chain=True
)
body = body.fillet(
    2, edges=Edges.from_profile(bore.profile), tangent_chain=True
)
body = body.fillet(
    1.5, edges=Edges.from_operation("TopPad", faces=(Faces.TOP,))
)
body = body.fillet(
    1.99, edges=Edges.from_operation("SideRibs", faces=(Faces.FRONT, Faces.BACK))
)
body = body.fillet(
    1, edges=Edges.from_operation(
        "FrontHoles", faces=(Faces.FRONT, Faces.BACK), include_repeated=True
    )
)
body = body.fillet(
    1,
    edges=Edges.between(outer.profile, outer_bottom)
        + Edges.between(outer.profile, inner_bottom),
    tangent_chain=True,
)
```

See the [complete diagnostic component](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e9ff2076/diagnostics/clamp_candidate.py).
That source passes references, rather than the sketch entities, between
its helper methods. Both representations of the excerpt use the same
candidate API.

For the nominal clamp the diagnostic selects 17 exact outer rim seeds,
two slit edges, two bore rims, four pad edges, six rib ends, eight hole
entrances and two groove seeds. With tangent chaining the outer and
groove blends extend beyond the seed edges. These counts describe the
nominal diagnostic, not constants to hardcode into a selector. The
selection must follow the actual modeled geometry.

### 2.6 Errors, edits and supported scope

| Situation | Intended behavior |
| --- | --- |
| Reference from an unrelated body or sketch | Reject; do not select an equal-looking entity |
| More than one possible application of the referenced entity | Reject ambiguous selection |
| Requested geometry is absent or no longer shares an edge | Reject if no valid selection remains; never pick an unrelated edge |
| Surviving edge split into several identifiable pieces | Select all relevant pieces |
| A split piece is not independently identifiable | Reject direct selection; with explicit tangent chaining, require evidence that the chain covers it |
| Saved bore diameter or extrusion dimension changes | Selected rims remain associated with the authored geometry |
| Earlier operation removes a selected edge | Do not recreate the edge or fall back to a coordinate |
| Existing named segment or named operation selection | Unchanged |

The bounded scope is finite directly applied sketch extrusions with
retained material history, including later applied cuts and joins and
the feature mirror history needed by the clamp. It excludes generated
sketch pattern member references, independent whole-body copies or
mirrors, arbitrary transforms and consuming Combine tools. Patterned
rib ends and mirrored hole entrances use the already accepted
operation selectors, not new profile-group behavior.

The new selectors are intended for the existing edge-modifier
interface. The current public measured cases exercise fillets.
Chamfer behavior and other edge-modifier applicability must be reviewed
against the existing API and verified where claimed; fillet tests alone
do not establish general modifier coverage. MitCAD coverage is unchanged.

## 3. Design and compatibility

### 3.1 Implementation approach

Use the existing model history, edge selectors, sketch executor and
edge-modifier execution path.

1. Resolve the original entity or named segment against the receiver's
   directly applied extrusion history before registering the modifier.
2. Store the resolved operation/entity reference in the neutral
   selection representation. Do not store a CAD edge index.
3. At sketch creation, record the actual curve identifiers returned
   for each authored entity, including its named segments.
4. At extrusion evaluation, observe the corresponding generated side
   faces and the original upper and lower caps. Classify the caps
   according to the original extrusion extent and sketch normal.
5. At modifier execution, locate surviving faces and their actual
   adjacent edges, including split descendants. For a profile-rim
   selector, pair the profile's side faces with the requested caps.
   For an intersection selector, pair the two selected side-face groups.
6. If exact selection is not possible for a split sibling, only an
   explicitly requested tangent chain may use verified neighboring
   seeds. Check the resulting blend for coverage of every omitted
   relevant edge. Reject an unproven chain.
7. Emit the existing edge modifier command. Do not add a different
   command per geometry type or silently substitute coordinates.

### 3.2 SolidCraft observations

The diagnostic sketch responses associate the authored rounded rectangle
with line and arc roots, the bore with a circle root and the slit with
four line roots. Surviving generated side faces carry these roots even
after cuts split them. The implementation uses the returned roots,
not the particular identifier strings from that diagnostic.

SolidCraft reports a `start` cap for one-sided extrusions. It is the
lower cap for a positive extrusion and the upper cap for a negative
extrusion. Symmetric and asymmetric extents report top and bottom
caps. Ignoring the start cap caused an actual two-rim verification
failure. The candidate now separates upper and lower observed cap sets
using the extrusion direction.

The [SolidCraft naming documentation](https://docs.solidcraft.io/dev/naming.html)
explains numbered split pieces that cannot be distinguished by their
persistent names alone. Do not treat those numbered pieces as
unconditionally exact selections. The clamp diagnostic uses exact
seeds with explicit tangent propagation for the remaining outside blend.

### 3.3 Compatibility and reference implementations

Preserve existing named profile, named operation and face selector
behavior, including S0197 and S0198. Existing model source requires
no migration. Models using the new reference form require S0199 or
a compatible later version. No new runtime or CAD dependency is
proposed.

The design log references production SCPF v0.30.9 and existing
named-segment selection. A side-by-side comparison of actual SCPF
public syntax and the equivalent SolidCraft UI selection workflow
has not yet been completed in this change document. This remains a
review item; do not claim a one-to-one mapping from a topology
diagnostic alone.

## 4. File-level implementation

The following groups cover the current candidate, not an instruction
to create a separate selection subsystem.

| File | Required change |
| --- | --- |
| `src/cbpf/frontend/shapes/shape2d.py` | Expose the proposed original entity reference |
| `src/cbpf/frontend/shapes/shape3d.py`, `src/cbpf/frontend/named_references.py` | Resolve selection on the receiver before applying a modifier |
| `src/cbpf/shared/geometry/contour_reference.py`, `src/cbpf/shared/geometry/edges.py` | Define reference and selection forms, retain existing selector forms |
| `src/cbpf/ir/shape.py` | Validate the resolved selection against the modeled history |
| `src/cbpf/backend/solidcraft/executors/sketch.py` | Record original sketch curve groups |
| `src/cbpf/backend/solidcraft/executors/solid.py`, `src/cbpf/backend/solidcraft/executors/topology.py` | Observe extrusion caps and sides, resolve current edge pairs and verify propagated blends |
| `src/cbpf/backend/solidcraft/edges.py` | Match surviving face groups, handle split descendants and verify coverage |
| `src/cbpf/backend/solidcraft/translators/modifiers.py`, `src/cbpf/backend/solidcraft/translators/plan.py` | Carry the resolved selection through the existing modifier execution |
| `api/modeling/geometry/edges.yml` | Document public arguments, examples, expected selections and limitations after API review |
| `docs/dhf/specifications/features/profile-group-edges.yml`, backend specification and verification files of the same name | Record approved functional requirements and link independent tests |
| `docs/dhf/design-log.md`, `docs/notes/plan.md`, `CHANGELOG.md` | Record reviewed design, active scope and accepted behavior at closure |
| `ci.yml`, `build.yml`, `tests/qualification.yml` | Keep existing primary and Extended verification routes |
| `tests/static/test_architecture.py` | Verify permitted dependencies; preserve other architecture rules |

## 5. Verification plan

Unit tests prove reference identity, validation and exact edge
selection. Public integration tests independently measure geometry
and saved edits. Differential comparison against the earlier clamp
is supplementary evidence; it does not replace independent geometry.

### 5.1 Reference and selection cases

| Case | Expected result | Current evidence |
| --- | --- | --- |
| Two contours in one extrusion | Correct original entity after a preceding modifier | Frontend test |
| Foreign entity | Explicit model-definition failure; registered roots unchanged | Frontend test |
| Ambiguous repeated application | Explicit rejection | Review test coverage |
| Split descendant | All exact relevant pieces selected, unrelated group excluded | Backend test |
| Indistinguishable split edge | Reject direct selection; explicit chain must prove coverage | Backend test |
| Missing resulting blend | Explicit failure | Backend test |
| Multiple original entities and invalid selector combinations | Exact intended union or explicit rejection | Review test coverage |
| Named segment of a later applied cut | Select exterior intersection only, not cut floor | Clamp diagnostic; review focused test coverage |

### 5.2 Independently measured models

The tests use an 80 × 60 mm rounded rectangle (R5), a Ø20 mm
bore and 10 mm total extrusion depth. Apply R1 to the intended
bore entrances. Save, reopen and change the diameter to Ø24 mm.
Verify a closed body, independent volume and axial locations of
the toroidal blends.

| Test configuration | Expected blend center along sketch normal (mm) |
| --- | --- |
| Positive extrusion, both | 1, 9 |
| Positive extrusion, bottom only | 1 |
| Negative extrusion, both | -9, -1 |
| Negative extrusion, top only | -1 |
| Symmetric extrusion, both | -4, 4 |
| Asymmetric (-3, 7), top only | 6 |
| Asymmetric (-3, 7), bottom only | -2 |

For bore radius r, depth h, fillet radius a, and n selected
entrances, use the independent expected volume:

```text
V = h * (80 * 60 - (4 - pi) * 5^2 - pi * r^2)
    - n * 2 * pi * (r * a^2 * (1 - pi/4) + a^3 * (5/6 - pi/4))
```

Keep the existing absolute volume tolerance of 0.0001 mm³
and axial location tolerance of 0.000001 mm.

For the slit model in §2.4, the original material area is
80 × 60 − 10 × 10 mm². A 1 mm fillet on each selected
longitudinal edge removes 10 × (1 − pi/4) mm³. Verify one
or two selected edges, a closed body and independent volume.

The current public cases are in
`tests/integration/forge/test_public_profile_group_edges.py`.
The original identity and split tests are in
`tests/unit/frontend/test_profile_group_intent.py` and
`tests/unit/backend/solidcraft/test_profile_group_edges.py`.

Review the need for additional simple outside-rim, sketch-plane,
saved slit/groove edit and chamfer cases against the finally approved
functional scope. Do not mark unexecuted cases as passed.

### 5.3 Full consumer verification

Use the same original clamp modeling order and all seven radii.
No coordinate fillet picks, duplicate contour geometry or helper
construction plane may be introduced for selection.

The [public consumer diagnostic](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e9ff2076/diagnostics/public_clamp.py)
compares the nominal model and nine separate saved edits against the
previous coordinate-based model: pad height 3, rib diameter 6,
slit width 10, blind hole diameter 14, blind hole depth 4, rib pitch
12, hole pitch 96, groove span 60 and groove depth 4 (all mm).
It checks the actual fillet seed groups, closed body, face area and
centroid signatures, volume and edited bounds.

The broader consumer request in #1205 also includes width, height,
depth and rib count edits. The nine-edit diagnostic does not establish
all of those cases. Review the final catalog verification matrix before
acceptance; do not silently substitute the diagnostic matrix.

Catalog issue [#694](https://github.com/brainboxemb/catalog.cad.cbpf/issues/694)
records a separate independently reproduced corner geometry discrepancy.
The SolidCraft and CadQuery minimal reproducer differs by about
0.063964 mm³, above the 0.05 mm³ catalog tolerance. This is not an
edge-selection error. Do not relax that tolerance, change the radii
or modeling order, or use the coordinate model as an independent
geometric oracle. Resolve or explicitly review that difference before
accepting the catalog model.

## 6. Work plan and acceptance

| Order | Work package | Required evidence |
| ---: | --- | --- |
| 1 | Review functional definition and proposed API | Agree on selector inputs, side semantics, composition, errors and scope; compare with existing API and SolidCraft UI |
| 2 | Review existing implementation against that definition | Confirm no duplicate selection subsystem, coordinate fallback or geometry-class rules |
| 3 | Verify focused cases | Identity, exact selected edges, split coverage, supported extents and independent geometry; address coverage gaps identified in review |
| 4 | Verify full consumer | All seven groups, saved edits and correct exclusion of unrelated rims; distinguish independent from differential results |
| 5 | Complete API/specification documentation | Signatures and examples match approved behavior and tests |
| 6 | Complete exact-head primary and Extended verification | All configured gates pass without weakening assertions |
| 7 | Integrate through existing step policy | Accepted DEV, permanent verification and identical immutable S0199 snapshot |
| 8 | Adopt accepted snapshot in catalog PR #693 | Full catalog model verification, review #694 separately, TEST publication and catalog review |

The implementation was started before the functional/API review was
complete. Step acceptance is not established by a working clamp alone.
Do not start a new modeling capability to bypass review of this one.

## 7. Evidence and outstanding decisions

| Evidence | Meaning |
| --- | --- |
| [53292482320](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53292482320) | Original topology diagnostic: all seven groups reproduced the coordinate reference |
| [53295234836](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53295234836) | Public candidate: nominal clamp and nine saved edits match the coordinate reference; differential evidence only |
| [53295326671](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53295326671) | Earlier Draft failed measured positive one-sided extrusion rim count |
| [53296462641](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53296462641), [53296754274](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53296754274) | Topology probes explain the start cap and extent-dependent cap naming |
| [53293061209](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53293061209) | Separate independent corner discrepancy, catalog #694 |

The corrected cap observer and expanded tests are present in the
reviewed candidate `8c461253`. This evidence index does not claim
that this revision or any subsequent revision has passed all gates.
Check the current PR head and linked runs for execution status.

Open decisions: direct entity versus explicit profile reference syntax,
the precise supported combinations and modifier coverage, and the
reference implementation/UI comparison. These require review rather
than an undocumented API expansion. No merge or snapshot acceptance
is implied by this documentation update.
