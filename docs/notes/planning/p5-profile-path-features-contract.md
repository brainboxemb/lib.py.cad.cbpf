# P5 — Sweep, Pipe and Coil

Design for review, 2026-12-16. Refs #947/#948, #1115, #1118.
Updated 2026-12-17 against accepted S184 DEV with its review, ca889fd3.
Public sketch relations and associative references are parked by the maintainer.
This is forward design preparation, not a new numbered milestone or
product implementation approval.

## 1. Functional gap and grouping

Sweep, Pipe and Coil provide new solid generation rather than another
architecture correction. Existing Extrude, Revolve, Loft, Path2D and
path pattern remain valid and must not be reimplemented.

| Operation | Distinct modeled behavior |
| --- | --- |
| Sweep | Carry a selected closed profile along an authored path; control orientation, twist, scale or rails where supported |
| Pipe | Carry an explicitly sized circular solid or hollow section along a path |
| Coil | Create a helical solid using a built-in or authored sketch section, axis, handedness and independent height/pitch/turn constraints |
| Face-based Loft | Existing Loft extension; separate section-reference behavior, not a new path sweep |

Sweep and Pipe share exact ordered path selection. Coil shares material
and sketch-section handling but has distinct axis and helix semantics.
They are candidates for a coherent functional delivery family, not a
reason to create a universal feature dispatcher. Review whether Coil
fits in the same milestone based on actual implementation and evidence,
not a desire to allocate one step per command argument.

## 2. Pinned SolidCraft command contract

Use SolidCraft 0.61.0 at
4779e45a4dc7e81bded1b43a708281fc55cd3988.
Sources: crates/engine/src/schema/features.rs (SweepParams, SweepShape,
PipeParams) and crates/engine/src/schema/features_more.rs (CoilParams).

### Sweep and Pipe

| Input | Sweep | Pipe |
| --- | --- | --- |
| Path | path_sketch + ordered curve IDs, or path_body + edge picks | Same initial single-sketch or body-edge path form |
| Cross-sketch path | Sweep can use exact curve references belonging to another sketch | Do not infer this variant from Sweep; Pipe path list is a separate schema |
| Section | Selected closed sketch profiles or planar face | diameter; optional wall, strictly between zero and half diameter |
| Shape control | perpendicular default, other supported orientation, twist within ±1440 degrees, end scale 0.01–100 | Circular section follows path |
| Rails | One/two rails set profile rotation/size; path cannot have sharp corners; conflicts with orientation/twist/scale | Not a Pipe mode |
| Material | Explicit new/join/cut/intersect, fixed targets where selected | Same, with existing result ownership restrictions |

A guide is not a set of independently sampled points. Keep authored
curve order and exact reference identity in the saved feature. Preserve
distinct section and path ownership and do not infer general
cross-occurrence support from a same-owner witness.

### Coil

The pinned command accepts turns/revolutions, pitch and height. When
turns and pitch are both authored, height is not used. A declarative
CBPF contract should reject conflicting inputs rather than silently
ignore a user parameter. Select the useful two-of-three combinations
after checking the corresponding schema and measured geometry.

With a built-in section, diameter describes the helix, section_size
describes the wire section, and the section kind, position and end cut
are separate options. A custom sketch section excludes built-in
diameter/section/phase controls; its plane and position define radius
and phase. Exactly one closed profile without holes is required.

Clockwise controls handedness; reversed controls axial travel. Do not
conflate these or use a negative pitch to silently reverse a coil.
Height measured along the helix center line differs from overall
height including the section's end reach. Review fractional turns,
both directions, end cuts and actual supported combinations before
claiming coverage.

## 3. Proposed public direction (not implemented)

Keep the existing model idiom in which a completed Sketch is the source
of a solid feature, and a completed path supplies the path dependency.
Candidate examples for review:

```python
# Proposed public source only; not an available API.
body = profile.sweep(path=guide, twist_deg=twist_deg)
tube = guide.pipe(d=outer_mm, wall=wall_mm)
spring = section.coil(turns=turns_count, pitch=pitch_mm, axis=Axis.Z)
```

Decide the Pipe receiver together with existing OpenSketchChain and
Sketch.path authoring; do not create multiple interchangeable path
builders. The earlier Shape.path_pattern accepts a completed Sketch,
so use that ownership principle for Sweep/Pipe unless an exact
open-chain handle is required for disambiguation. Built-in Coil may be
a separate primitive-style entry point, while sketch-section Coil
belongs on the sketch. Choose one supported public spelling for each
actual geometry intent.

Existing material composition via Shape addition/subtraction remains
the public contract; command operation and targets are adapter details.
Do not expose an implicit all-bodies-touched default through these
new features. A fixed-target composition must retain its exact
receiver, and a new-body feature must not consume source path geometry.

## 4. Current CBPF source owners

| Existing source | Design implication |
| --- | --- |
| frontend/sketch.py Sketch and OpenSketchChain | Reuse completed scope and exact handle; current open chain can contain line and tangent arc. The public relations package #1115 is parked and is not a dependency. |
| frontend/bodies/shape.py Shape.path_pattern | Existing exact path Sketch ownership and register(result, self, path). Preserve its existing closed-contour restriction until widening is independently qualified. |
| ir/shape.py BodyPatternIR | Existing path field carries SketchIR; validates one unrounded closed principal-plane contour. Sweep/Pipe may require a shared path validator for additional roles only when the actual consumers agree. |
| backend/solidcraft/executors/solid.py | Current pattern_path binding creates one sketch and binds its observed boundary IDs, cached by exact intent identity. Reuse this actual sketch and ordered-path mechanism where equivalent. Do not copy coordinates into a second guide sketch. |
| backend/solidcraft/translators/sketch_features.py | Existing standalone Extrude/Revolve/Loft planning owns common post-feature translation. Integrate new sketch-derived features through the same actual plan and material result machinery. |
| ir/revolve.py AxisLineIR | Inspect existing owner-local axis semantics for custom-section Coil; do not create a duplicate positioned-axis type if its contract suffices. |
| Material operation/result owners | Existing scalar, aggregate, exact source and receiver semantics are acceptance constraints. Add only operation-specific eligibility. |

The current OpenChainIR and closed ContourIR provide authored segment
order. A closed contour is not automatically a valid open path; use
the actual operation's selection and end behavior. Keep the existing
pattern/contour-flange semantics unchanged. No general reference registry,
runtime change or geometry kernel.

## 5. Acceptance cases with independent geometry

Pinned upstream tests in crates/engine/src/cmd/patterns_tests.rs
7599–7666 establish cross-owner planar Sweep and Pipe path recomputation
on moved occurrences (fresh comparison). The schema and those tests
are not proof of public CBPF support. Use simple owner-local initial
cases first, then qualify actual cross-owner combinations when the
reference package supports them.

| Witness | Independent expected geometry |
| --- | --- |
| Straight circular Sweep, radius r=5, path L=20 | Closed cylinder, volume pi*r²*L = 500*pi mm³; exact end bounds |
| Straight rectangular Sweep, 4×6 profile, L=20 | Volume 480 mm³; exact section orientation and bounds |
| Straight Sweep with linearly changing scale s=2 | For constant straight axis, area A=24, length 20: V=A*L*(1+s+s²)/3=1120 mm³; independent start/end section sizes |
| Pipe outside diameter 10, wall 2, straight L=20 | Inner radius 3, outer 5: V=320*pi mm³; bore stays open |
| Smooth quarter-circle Pipe path, R=30, outside radius 2 | For nonoverlapping smooth path and perpendicular circular section, volume pi*2²*(pi*30/2)=60*pi² mm³; exact section and endpoints |
| Custom-section Coil | Pinned features_more_tests.rs 4526–4558: 1 mm² axial-plane section, centroid radius 10.5, 3 turns/pitch 8 gives V=63*pi mm³, z=-0.5..24.5 |
| Coil cut composition | Pinned 1 mm² radial profile centroid 18.5, 3 turns removes 111*pi mm³ from exact shaft; one material receiver |
| Saved edits | Independently change path length, profile, wall, twist or helix pitch/turns; recompute geometry; preserve actual feature/reference IDs and unaffected witness |
| Invalid inputs | Disconnected or ambiguous path, wrong owner, missing profile, zero path, invalid wall, conflicting rails/shape controls, invalid turn or pitch, conflicting height; no partial owner mutation |

Analytic volume is necessary but insufficient for twist, orientation,
rail fitting or handedness. Check end section placement, sampled
intermediate section orientation and actual path association independently.
Use measured exact geometry or comparison against a freshly authored
reference when the analytic formula is not applicable.

## 6. Ordered work and exit

1. Use the existing coordinate-driven Sketch and OpenSketchChain path
   semantics. The parked #1115/#1118 packages are not dependencies.
2. Run only missing direct feasibility cases on isolated research
   branches; retain the existing upstream evidence. Review the public
   signatures and supported feature/material combinations.
3. Implement approved families through the current neutral sketch,
   path, plan and material owners. Qualify source inputs, units,
   serialized intent and exact command mapping at the cheapest layer.
4. Qualify independent geometry, edits, exact references and real
   material compositions with representative model source.
5. Accept the coherent package with existing full qualification,
   DEV integration and immutable archive.

Do not claim all rail, arbitrary 3D path, edge selection, multi-profile,
cross-component or aggregate material combinations from the initial
witnesses. Keep their exact remaining contracts visible and avoid
reopening R1–R5. No runtime, production SCPF or MAIN change.


## Direct operation replay evidence (16 December 2026)

Research #1122, revision 0220d15e, [run 49784737504](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49784737504), passed **8/8** focused direct-command cases. This establishes concrete initial owner-local scope, not public CBPF acceptance.

| Operation | Measured independent edits and acceptance |
| --- | --- |
| Circular Sweep | Dimensioned straight path length and independent profile radius; retained sketch and curve IDs; cylinder volume and bounds |
| Scaled rectangular Sweep | Path length and end scale (2 and 0.5); analytic volume A L (1+s+s²)/3 and maximum section bounds |
| Solid Pipe | Editable straight path and diameter; closed material and classification of an interior center point |
| Hollow Pipe | Independent length, outer diameter and wall; annular volume and open bore confirmed by center-point classification |
| Custom-section Coil | Independent pitch and fractional turns, fixed original section identity; screw-sweep volume and axial reach |
| Invalid Pipe wall | Zero, equal to radius, and greater than radius all refused atomically; timeline, bodies, parameters and original path unchanged |

Each successful solid case retains actual feature and source identities through cold reopening after parameter edits. The path is an original constrained sketch line, not sampled coordinates. The Sweep and Pipe definition both retain the exact path sketch and ordered curve list. The Coil custom profile is a radial-axial section; the measured volume is 2π n A r_centroid, not circumference multiplied by a guessed section along the helix. The pinned schema and actual implementation distinguish Sweep's cross-sketch curve entries from Pipe's one-sketch path contract; do not broaden Pipe based on Sweep evidence.

The first focused run 49784559892 stopped on formatting. Revision 0220d15e corrected formatting and used the supported document.inspect read-only operation for atomic refusal. No geometry assertion was removed.

The initial public design can therefore focus on these measured modes with existing Sketch and ordered path ownership. Curved/closed paths, rails, arbitrary topology, component placement, handedness combinations and further material compositions retain explicit open verification requirements. No new generic feature hierarchy is justified by these witnesses.


## 7. Concrete path ownership and initial public contract for review

Use the existing completed Sketch as path owner, consistent with
Shape.path_pattern(path=...). It already carries the exact sole open
chain or closed contour and participates in the authoring registry.
The current public Sketch.chain(...).line_to(...).finish() and
Sketch.line(...) author the measured straight guide. The existing chain also supports a line followed by a tangent arc
with a fixed endpoint. Qualify that actual path separately; do not
require a public solver or invent another path builder.

Proposed initial public spelling:

```python
# Design for review; the Sweep and Pipe calls are not implemented.
from cbpf import Circle2D, Parameter, Plane, Sketch

length_mm = Parameter("length_mm", 20)
radius_mm = Parameter("radius_mm", 5)

with Sketch("Section", plane=Plane.XY) as profile:
    Circle2D(r=radius_mm)

with Sketch("Guide", plane=Plane.XZ) as guide:
    guide.line(start=(0, 0), end=(0, length_mm))

body = profile.sweep(path=guide, name="Swept")
# In an independent model, use the same path-owner contract:
# tube = guide.pipe(d=10, wall=2, name="Tube")
```

The public XZ local vertical direction is +Z. The direct SolidCraft
research used negative local Y on its named XZ plane because that
engine plane has the opposite vertical axis. Current SketchTranslator
already emits the explicit CBPF XZ basis. Reuse this translation;
do not reverse or negate the user-authored path again in Sweep/Pipe.

| Intent | Candidate first delivery | Existing owner and restriction |
| --- | --- | --- |
| Sweep profile | Completed Sketch, one supported closed selected material region | Existing sketch/region selection; exact profile identity |
| Path for Sweep/Pipe | Completed standalone Sketch, one connected ordered open chain | Existing chain lifecycle; no generated or ambiguous boundary |
| Sweep shape controls | Perpendicular default, independent end scale; twist if separately proven | Unitless scale and degree expression retained; no implicit guide sampling |
| Pipe section | Explicit outside diameter and optional wall | Positive diameter; 0 < wall < radius; omitted wall is solid |
| Coil custom section | Completed radial-axial Sketch, positive independent pitch/turns | Existing section ownership; fractional turns allowed as measured |
| Material composition | New body plus explicit receiver cut/join only where proven | Existing material-result ledger; no all-touched default |

The new paths are not necessarily equivalent to the closed unrounded
contour accepted by BodyPatternIR. Reuse the current sketch executor
and observed curve order; only share a path selection helper where
the actual source eligibility and result contract agree. Keep the
existing path-pattern boundary unchanged.

One source path and one material section remain nonconsuming
dependencies of Sweep/Pipe. Register the result with the exact source
owners, as path_pattern already does, and do not leave a separate
unconsumed sketch root. In a backend plan, bind the observed path
sketch and ordered curve IDs once. If a guide is shared by more than
one qualified consumer in the same model, use the existing
owner-scoped sketch-binding mechanism and verify actual shared
identity, rather than duplicate its coordinates or silently create
multiple independent guides. No universal reference manager.

The measured straight pipe and sweep cases and custom coil establish
an initial implementation candidate. Research #1122 was extended at
3083468c with three curved-path cases: circular Sweep, solid Pipe and
hollow Pipe on an original quarter-circle arc of radius 30. The
independent geometric expectation is the circular or annular section
area times pi*30/2; the center of the hollow section must remain
outside material. The actual feature must retain its guide sketch and
curve IDs through independent section edits and reopening. These
additional cases have direct engine qualification as recorded in section 8, not public CBPF acceptance.

Before implementation, select the exact public method signatures,
supported orientation/scale/twist controls, section and path forms,
and Coil quantity combinations. Do not infer the built-in Coil
section modes, rail fitting, height-derived turns, reversed/clockwise
combinations or arbitrary path edges from the existing eight cases.
The aim is one coherent functional delivery with verified distinctions,
not a sequence of one-argument milestones.


## 8. Qualified direct research expansion and quantity contract

The later direct research revision d1ac5eed925cbb888c9442b8b16d2acffa866db5
in #1122 passed all 15 selected SolidCraft cases in
[run 49796040083](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49796040083).
The exact qualify-read-only log reports 15 passed, 955 deselected
(14.31 seconds for the selected backend cases; 55.0 seconds for focused
qualification). The three quarter-arc cases described above and four
additional Coil quantity cases are therefore measured, not pending.

| Additional witness | Observed acceptance |
| --- | --- |
| Quarter-arc circular Sweep | Original arc radius 30 and stable guide/section identities; independent section radius 2 to 3; analytic swept volume and bounds |
| Quarter-arc solid Pipe | Original arc and diameter 4 to 6; analytic volume and interior centerline |
| Quarter-arc hollow Pipe | Same arc and diameter edit plus wall 0.5 to 1; analytic annular volume and excluded centerline |
| Custom section Coil, height + pitch | Independently editable height and pitch; derived fractional turns, analytic screw-sweep volume and axial reach |
| Built-in circular Coil, height + pitch | Same independent quantity behavior; diameter 40, section size 2 |
| Custom section Coil, height + turns | Independently editable height and fractional turns; derived pitch, analytic volume and axial reach |
| Built-in circular Coil, height + turns | Same quantity behavior with built-in section |

All seven cases retain the exact feature and applicable source identities
and verify the saved/reopened model. These cases do not prove a public
arc builder or arbitrary path connectivity. The quarter-circle guide in
the direct test is fixed original geometry, not an independently edited
radius. Keep that distinction in the public acceptance criteria.

### Candidate quantity combinations

For the proposed Coil family, require exactly two of three positive
finite scalar quantities. Retain the authored pair rather than convert
the derived quantity into another authored expression.

| Authored pair | Derived geometric quantity | Example |
| --- | --- | --- |
| pitch, turns | height = pitch * turns | 8 mm and 3 turns gives 24 mm axial centerline reach |
| height, pitch | turns = height / pitch | 24 mm and 10 mm gives 2.4 turns |
| height, turns | pitch = height / turns | 24 mm and 2.5 turns gives 9.6 mm pitch |

Turns and scale are dimensionless; pitch, height, outside diameter and
wall are lengths. Fractional turns are legitimate, not an integer
pattern count. In particular do not reuse the existing pattern count
validation for Coil. Reject three simultaneous inputs, missing pairs,
nonpositive and nonfinite initial values. Do not silently drop height
when all three inputs are supplied. The independent expression pair
must remain editable in the saved SolidCraft model.

The direct custom-section pitch/turns case and all four height-based
cases passed. Built-in circular pitch/turns public coverage is still a
required witness if offered; do not treat all shape and quantity
combinations as already verified. Additional built-in section kinds
and independent handedness/travel reversal remain unqualified.

For the measured 1 mm² custom radial-axial section at centroid radius
10.5 mm, volume is 2*pi*turns*10.5 mm³; axial bounds are
-0.5 to height+0.5. For the built-in circular section of radius 1
at helix radius 20, the volume expectation is
2*pi*turns*pi*20 mm³ and the axial bounds are -1 to height+1.
Overall solid height must not be presented as the authored helix height.

### Concrete S186 boundary after the maintainer's priority decision

Public Sketch Relations (#1115) and Associative References (#1118)
remain parked. Neither is a prerequisite. The existing public
Sketch.line and Sketch.chain produce coordinate-driven open guides.
Qualify one straight guide and the current line/tangent-arc guide
through existing SketchIR and observed curve bindings. The direct
standalone quarter-arc test is evidence for the engine, not permission
to expose a new solver-based arc builder. If a standalone open arc
is required, review it as a bounded coordinate-driven geometry
capability, not the parked public constraint package.

Use the current completed Sketch as the path owner, consistent
with Shape.path_pattern. Candidate signatures for review:

~~~python
profile.sweep(path=guide, scale=1, name=None)
guide.pipe(d=10, wall=None, name=None)
section.coil(axis=Axis.Z, pitch=8, turns=3, name=None)
Coil(d=40, section_d=2, pitch=8, turns=3, axis=Axis.Z)
~~~

The Tube API already uses d and wall; use the same outer diameter
and inward wall vocabulary for Pipe. A missing wall is solid.
For built-in circular Coil, d is the helix centerline diameter,
not overall solid diameter; section_d describes the wire. Custom
section Coil derives radius and phase from the authored section.
Exactly two of pitch, height and turns are required, with units
and fractional turns as above. Names and scale preserve existing
conventions; twist, rails, arbitrary topology paths and advanced
helix orientation are not included without the corresponding
measured consumer need.

These are proposed public signatures, not implemented methods.
No source, runtime, new reference hierarchy or MAIN change.


## 9. Reconciliation with the S185 common operation candidate

Design checkpoint against S185 candidate 559d974e (#1128), not an
accepted DEV dependency. Before implementation, reconcile the exact
accepted DEV source and archive. The following proposed concrete
operations extend the existing OperationIR contract; they do not
introduce another feature hierarchy or a new Shape variant.

| Candidate operation | Exact non-material operands | Operation-owned parameters |
| --- | --- | --- |
| SweepIR | profile: completed SketchIR; guide: completed SketchIR | scale (dimensionless), initial supported profile/path eligibility |
| PipeIR | guide: completed SketchIR | d, optional inward wall (lengths) |
| CoilIR (custom) | profile: completed radial-axial SketchIR; axis: existing AxisLineIR if applicable | exactly two of pitch, height, turns |
| CoilIR (circular) | axis: existing AxisLineIR if applicable | centerline diameter, section diameter, exactly two of pitch, height, turns |

The two Coil section modes are mutually exclusive typed inputs. A built-in
circular section does not acquire a fictional profile sketch; a custom
profile does not acquire a redundant diameter or wire size. Confirm the
existing axis contract before implementing either. Do not copy the
Revolve-specific planar axis constraints blindly.

```mermaid
classDiagram
    class OperationIR {
        +to_dict()
        +lineage()
        +auxiliary_operands()
        +operands()
        +material_dependencies()
    }
    class ShapeIR {
        +geometry
        +producer
        +operations
    }
    class OperationCollection {
        +ordered()
        +source_path(role)
    }
    class SweepIR {
        +profile
        +guide
        +scale
    }
    class PipeIR {
        +guide
        +diameter
        +wall
    }
    class CoilIR {
        +section
        +axis
        +quantities
    }
    class SketchIR
    OperationIR <|-- SweepIR : proposed
    OperationIR <|-- PipeIR : proposed
    OperationIR <|-- CoilIR : proposed
    ShapeIR --> OperationIR : geometry
    ShapeIR --> OperationCollection : receiver history
    SweepIR --> SketchIR : profile
    SweepIR --> SketchIR : guide
    PipeIR --> SketchIR : guide
    CoilIR --> SketchIR : custom profile only
```

All standalone solid creation operations have no earlier material
receiver. The operation-owned auxiliary operands expose existing
objects by semantic role; they do not create new shapes or material
dependencies. Keep profile and guide distinct even if their geometric
coordinates happen to agree. Registration and owner validation must
preserve exact original objects and reject ambiguous or foreign owners.

The new concrete producers should not require modifying the
ShapeIR geometry type, OperationCollection traversal, OperandCollection,
or common relative-move behavior. Any such change must identify an
actual gap in the common contract rather than add another per-feature
type check. An explicitly composed Boolean still owns the receiver and
tool roles. Native application to that exact receiver is a separate
qualified lowering decision, not a second representation of history.

```mermaid
sequenceDiagram
    participant A as Existing frontend authoring
    participant O as Proposed concrete OperationIR
    participant P as Existing shape/feature planning
    participant S as Existing sketch executor
    participant R as Existing material result ledger
    A->>A: Validate completed source owners and parameters
    A->>O: Create typed operation with exact source objects
    A->>A: Register ShapeIR and consume source roots
    P->>O: Inspect concrete operation and operand roles
    P->>S: Bind original profile/guide and ordered curve IDs
    S-->>P: Owner-scoped observed source identities
    P->>R: Execute concrete command on explicit material scope
    R-->>P: Observed result identity
```

Reuse the existing standalone feature plan and common post-feature
translation. Introduce only concrete command data and the binding
needed by the operation. Preserve the existing PlannedCommand
authored-result identity and result-ledger contract. In particular,
do not turn the existing pattern-only path fields into a large
untyped optional parameter bag. Inspect the actual pattern path
binding and sketch cache before deciding the smallest shared
representation of observed ordered guide curves. Keep validation of
closed contour patterns separate from validation of open sweep guides.

### Implementation review gates

1. Authoring/IR tests prove public construction, exact operands,
   independent units, and invalid-input atomicity without CAD.
2. Source tests prove the existing sketch basis, ordered guide
   references, and exact material target in each concrete command.
3. Runtime tests reproduce independent analytic geometry and cold
   reopening from public models; compare the direct research results
   without confusing engine feasibility with CBPF acceptance.
4. Compose each accepted new solid with an existing receiver and
   qualify a shared-history/placement witness. Do not claim arbitrary
   applied pattern or topology reference support from a new-body test.
5. Check the actual diff: no new producer whitelist in the common
   ShapeIR, no duplicate receiver history, no new ledger, no parked
   relation solver dependency. Document remaining adapter-specific
   eligibility rules and exact evidence.

Named sweep/pipe/coil boundaries are not part of this initial scope.
The S185 linear and circular boundary mapping does not by itself
establish a physical correspondence for a general path or helix.
The signatures in section 8 remain proposed; this reconciliation
does not authorize implementation against an unmerged S185 candidate.


## 10. Exact guide binding review against S185 candidate

Source inspected at 168a04d28e0fd3b6542d3ae6dfe8ca0d13ed8812. The S185 candidate still qualifies
on the existing SolidCraft 0.61.0 runtime. This note does not
authorize a new public contract or implementation before R6 closes.

| Existing owner | Actual responsibility | S186 implication |
| --- | --- | --- |
| `frontend/sketch.py`, Sketch.line / Sketch.chain | One completed open-chain Sketch and its exact original owner. | Use the completed Sketch, not a second path builder or copied points. |
| `ir/sketch.py`, SketchIR.open_chain | Open chain is distinct from closed entities and pattern operations; existing plane/owner validation stays intact. | Do not widen unrelated closed-profile or pattern eligibility to admit guides. |
| `backend/solidcraft/executors/sketch.py`, SketchExecutor.create | Returns original observed sketch ID and ordered boundary curve tuples, checks zero closed profiles for an open chain, and verifies observed curve identities. | Reuse the returned ordered boundary tuple; a guide must not pass require_single_profile=True. |
| `backend/solidcraft/executors/solid.py`, pattern_path binding | Caches exact path sketch ID and one ordered observed boundary by authored object identity inside material execution. | Reuse this measured binding mechanism if the new operation needs the same guide; keep the cache owner-local and validate a single intended boundary. |
| `backend/solidcraft/translators/section_feature.py`, SectionFeaturePlan | Ordered closed sections, command validation, sketch identity binding. SolidExecutor creates every section with require_single_profile=True. | A Sweep has different profile and guide roles; do not disguise the guide as an extra closed section. Pipe has only a guide. Coil custom section uses the existing closed-section boundary where the measured contract agrees. |
| `backend/solidcraft/translators/sketch_features.py`, SectionFeaturePlanner | Shared standalone and explicit direct join/cut plans; emits the actual command and optional post-feature Move. | Preserve explicit material participation and original authored result. Do not copy the existing planner per feature. |

The initial implementation should keep one ordered physical boundary
binding, not infer paths from the order of sketch.inspect records or
sample the curve geometry into a second sketch. The returned boundary
order already follows the authored sketch command sequence. No new
generic path registry, command ledger or public path class is justified.

The existing SectionFeaturePlan assumes closed sections. Do not
generalize that contract with unused optional fields merely to fit
Pipe. At implementation review, choose the smallest shared binding
based on the actual three command contracts and preserve the current
Revolve/Loft path. In particular, do not add a per-feature typed
inspection alias to PlannedCommand just for tests. Tests should inspect
the actual plan and its dependency/command binding contract.

Acceptance additions: assert guide identity and ordered curve list in
the bound Sweep/Pipe command; assert closed profile versus open guide
requirements independently; assert the same original guide remains
associated after a saved path-length edit. Keep existing Path Pattern
closed-contour tests and contour-flange open-chain tests unchanged.
No runtime pin, numbered Step, or product implementation changed by
this review.

## 11. Reconcile the design with merged S185 (19 December 2026)

S185 is merged as `65c25d96600187ce6a81e39b4b70af350705b545`
(#1128); permanent acceptance is still running at this checkpoint.
The runtime remains SolidCraft 0.61.0. This review does not change
the product or assign a new milestone before permanent S185 acceptance.

### Actual reuse, not another feature framework

- `ShapeIR.geometry` is an OperationIR; its `producer` and
  `operations` do not enumerate producer families. Sweep, Pipe and
  Coil should be concrete creation operations, exposing their exact
  sketch/axis operands through `auxiliary_operands()`. They must not
  add a new material history, a synthetic receiver or a second
  operation collection.
- `frontend.authoring.register(result, *operands, intent=...)`
  checks application ownership before removing roots. Validate all
  completed owners and scalar input before that commit. For Sweep,
  both source sketch roots are consumed by the registration, not
  physically by a Boolean. Invalid input must leave the authoring
  scope unchanged. Coil built-in has no profile operand.
- `SectionFeaturePlanner` has the registered standalone/direct
  lowering and `_emit_feature` already handles optional post-feature
  placement. Its current `SectionFeaturePlan` accepts only nonempty
  closed-section dependencies; the executor enforces exactly one
  profile per section and records the feature identity. Custom Coil
  fits the closed-section role; Sweep needs a closed section plus a
  separate open guide; Pipe needs only the guide. A built-in Coil
  requires neither. Do not feed these three distinct demands through
  fake closed sections or a separate copy of the material planner.
- `SketchExecutor.create` returns the sketch ID, ordered observed
  boundary tuples, normal sign and selected profile data. The open
  chain's zero-profile and curve-identity checks are already in this
  owner. The path pattern loop in SolidExecutor currently caches the
  one boundary and sketch ID by exact authored identity, local to the
  owner execution. Extract/reuse that actual ordered path binding for
  Sweep/Pipe if their evidence agrees. Closed pattern paths and open
  feature guides retain their individual eligibility.
- S185 `Command.result_role`, `target_demand` and
  `preserves_target_result` are command-owned semantics;
  `PlannedCommand.bind_material` resolves exact scalar/set/fixed
  keys. Reuse these contracts and the observed transition and
  BodyExecution ledger. A creation operation has no material target;
  an applied feature changes only its explicit receiver. Do not
  infer stable cardinality merely from a single observed body or
  broaden the fixed-participant extrusion contract.
- `AxisLineIR` is an existing normalized infinite owner-local line
  with symbolic origin; RevolveIR owns its separate coplanarity check.
  Reuse the line only where the Coil schema actually consumes it.
  The measured initial Coil cases use the default Z axis; arbitrary
  axis binding and direction controls are not yet proven.

### Initial verification sequence

| Layer | Concrete witness |
| --- | --- |
| Authoring and neutral intent | Exact completed source ownership, invalid-input atomicity; positive dimensional values; exactly two Coil quantities; built-in versus custom section distinction |
| Planning and command mapping | One closed profile and one open guide for Sweep, guide only for Pipe, no fictional section for built-in Coil; bound path IDs in authored line/arc order; explicit receiver only |
| SolidCraft geometry | Straight and tangent curved guide, solid/hollow Pipe, scaled Sweep, both Coil section modes and each measured quantity pair |
| Persistence | Independent profile/path/wall/pitch/turn edits within measured scope; reopened feature and original reference identities; restoration and unchanged witness |
| Composition | Existing join/cut lowering, no producer whitelist in common ShapeIR, no additional history or result ledger; do not claim new direct application modes without physical evidence |

Keep the candidate signatures from section 8 for maintainer review;
do not infer approval of twist, rails, arbitrary topology paths,
axis variants or public sketch relation authoring from the measured
research.

### Remaining direct evidence

Research #1122 was based on S182. It is not mergeable into current
DEV and must not be used as a product integration path. Its 15
successful cases remain historical evidence. The additional test
source at `d4451ed9` adds a built-in circular pitch/turn pair and
three line/tangent-arc guide cases with the same independent oracles
as the original cases. A straight lead of 20 mm and a radius-30
quarter arc have length 20 + 15*pi mm. The three curved features
must retain both ordered curve IDs; the expected volume is the
independent circular/annular area times that path length.
The actual fixed guide is not a radius-edit proof.

A separate current-base research PR #1131 runs these 19 cases on
merged S185 without changing product code, runtime or active step.
The first focused run 50474882019 refused formatting; its exact
correction is `1768315e`. Exact focused [run 50474966426](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/50474966426) at `1768315e` passed **19/19** selected CAD cases (989 deselected; 14.83 s case execution, 15.1 s backend phase, 51.0 s focused qualification). This includes both original and three ordered tangent guide cases, and all three quantity pairs for both Coil section modes. No public model, join/cut expansion, editable bend radius or non-default axis is established by this research. The diagnostic remains separate from product acceptance; no research merge or publication is requested.

S185 permanent primary run 50474387794 passed on DEV `65c25d96`; immutable snapshot `3177c3db` has the same source tree `eb8a4227`. The current design now has an accepted implementation baseline. Review the proposed public spelling before allocating the product change.
