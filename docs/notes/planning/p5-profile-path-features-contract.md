# P5 — Sweep, Pipe and Coil

Design for review, 2026-12-16. Refs #947/#948, #1115, #1118.
Base: S182 accepted DEV with retrospective 022d1739.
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
tube = guide.pipe(diameter=outer_mm, wall=wall_mm)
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
| frontend/sketch.py Sketch and OpenSketchChain | Reuse completed scope and exact handle; current open chain can contain line and tangent arc. Public related three-point arc extension is planned in #1115. |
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

1. Confirm public path/reference semantics after #1115/#1118. Inspect
   exact pinned command fields and required current consumer roles.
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
Sketch.line(...) author the measured straight guide. The three-point
arc extension is part of the related-sketch candidate #1115; do not
invent another path builder for Sweep or Pipe.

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
# tube = guide.pipe(diameter=10, wall=2, name="Tube")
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
additional cases are pending qualification, not an accepted extension.

Before implementation, select the exact public method signatures,
supported orientation/scale/twist controls, section and path forms,
and Coil quantity combinations. Do not infer the built-in Coil
section modes, rail fitting, height-derived turns, reversed/clockwise
combinations or arbitrary path edges from the existing eight cases.
The aim is one coherent functional delivery with verified distinctions,
not a sequence of one-argument milestones.
