# Changelog

Changes to CAD-Bridge Python Forge (CBPF), newest first.

Step numbers identify development milestones, not Python package releases.
Versioned releases use the actual UTC release date. Step dates refer to the
original integration or recorded completion of the step, not a later archive
or promotion to main. Entries describe the features, fixes,
compatibility changes and known limits of that step. Research and design steps
without accepted software changes are marked separately. Historical entries
are based on available source and documentation; not every old signature or
test result has been independently verified. Examples use the package name
and API of the step in which they appear.

## [Unreleased]

## [Step 0201] - 2027-01-02

### Test infrastructure

- Separate repeated parameter-edit checks from representative saved-model
  checks. Preserve independent geometry measurements and test identities.
- Reduce unnecessary SolidCraft process starts and measure test execution costs.
  No public CAD API changes.

## [Step 0200] - 2027-01-02

### Public API and behavior

- **Fixed:** `Sketch.extrude(..., taper_deg=...)` and independent profile
  extrusion no longer restrict taper to rectangles and circles. Taper is
  an extrusion option; ordinary sketch region selection and result rules
  apply. The finite one-sided extent and angle limits remain unchanged.
  Existing models need no source migration.

## [Step 0199] - 2027-01-02

### Public API and behavior

- **Added:** Original sketch entity references through `Shape2D.profile`.
  `Edges.from_profile(outer.profile)` selects surviving extrusion rims;
  `Edges.between(outer.profile, slit.profile)` selects shared side edges.
  A named segment may also be used in the latter selection. Existing
  named selectors do not change. Finite directly applied sketch extrusions
  are the supported scope. Generated sketch patterns, independent body
  copies and transforms are excluded. Existing source needs no migration.


## [0.2.3] - 2026-12-27

This release makes applied feature patterns and mirrors more consistent
and upgrades the qualified SolidCraft runtime to 0.74.0. It combines
the separately accepted and archived Steps 0187 and 0188. Existing
Python modeling source needs no migration.

### Patterns and feature mirrors

A feature can be repeated together with the operations that depend on
it. For example, add a post to a plate, drill it, then repeat both the
join and the cut. The selection no longer depends on whether the post
was made with a box, cylinder or sketch extrusion.

- Rectangular patterns and feature mirrors support the measured
  complete join/cut groups with these three geometry sources.
- A direct earlier join can be selected across uninterrupted material
  applications, rather than only immediately after the join.
- An immediate join can be mirrored. A consuming extrusion cut and its
  own default linear row can also be mirrored without a Draft-specific
  rule.
- Direct two-section Loft joins and cuts support editable centered
  linear patterns. For example, repeat a tapered key on a plate:

  ```python
  from cbpf import Anchor, Axis, Box, Loft, Rectangle2D, Sketch

  copies_count = 2
  pitch_mm = 20
  plate = Box(100, 60, 10, anchor=Anchor.BOTTOM, name="Plate")

  with Sketch("Foot", offset=10) as foot:
      Rectangle2D(8, 8)
  with Sketch("Tip", offset=15) as tip:
      Rectangle2D(4, 4)
  key = Loft([foot, tip])

  plate = plate + key
  plate = plate.linear_pattern(
      key, count=copies_count, spacing=pitch_mm,
      direction=Axis.X, alignment="center",
  )
  ```

  Count includes the original. With center alignment the original stays
  at X = 0; count two at pitch 20 puts the keys at 0 and 20, while count
  three puts them at -20, 0 and 20. The saved model retains the selected
  Loft feature when count and pitch are edited. The tests verify its
  actual volume and positions.

### SolidCraft 0.74.0 compatibility

- The qualified external runtime is now SolidCraft 0.74.0, Docker
  v0.3.16. Invalid saved scale factors and invalid rounded-corner
  edits still fail; the native diagnostic format has changed.
- If one of two selected grid profiles is deleted, SolidCraft now
  warns that it omits that region rather than returning a feature
  error. The remaining selected bore is preserved, without selecting
  another curve in its place. The original selection IDs, warning
  and remaining geometry are verified after reopening.

All 4,303 existing functional test identities were retained during
the runtime upgrade. Geometry tolerances were not relaxed. See the
[S0187 review](docs/dhf/history/reviews/step0187-applied-operation-composition.md)
and [S0188 review](docs/dhf/history/reviews/step0188-solidcraft-074.md)
for independent geometry and saved-edit evidence.

### Compatibility and delivery

- Public method signatures and neutral IR are unchanged. Python 3.12
  or later is required; SolidCraft 0.74.0 is supplied separately.
- Ordinary body-pattern Boolean tools, symbolic primitive placement,
  shell face correspondence, Boss patterns and unmeasured compositions
  retain their previous limitations. The complete Loft clamp consumer
  remains a separate verification task.
- Backward compatibility of SolidCraft 0.74.0 saved files with older
  SolidCraft versions is not established. MitCAD remains experimental.
- Wheel and source distribution with SHA-256 checksums. No catalog
  dependency changes are part of this release.

## [0.2.2] - 2026-12-26

This release restores the pattern correction through the separately
qualified and archived Step 0186. It replaces the withdrawn v0.2.1;
users of v0.2.0 can upgrade directly. No model-source migration is needed.

### Public API and behavior

- **Fixed:** `Shape.linear_pattern(source, ...)`,
  `rectangular_pattern(source, ...)`, `circular_pattern(source, ...)`
  and `path_pattern(source, ...)` select the immediate applied join
  using the operation that added material to the receiving solid.
  Previously, some joins were rejected because of the geometry of the
  tool used to create the feature.

  Linear rows support joined boxes, cylinders and finite straight or
  rounded closed Path2D sketch extrusions on a displaced sketch plane.
  Direct cylindrical joins are also verified in rectangular, circular
  and path patterns.

  For example, add one rounded key to a plate and repeat it along X:

  ```python
  from cbpf import Anchor, Axis, Box, Close, LineTo, Path2D, Plane, Sketch, Start

  copies_count = 3
  pitch_mm = 15
  length_mm = 6

  plate = Box(100, 60, 2, anchor=Anchor.BOTTOM, name="Plate")

  with Sketch("Key", plane=Plane.YZ, offset=-20) as sketch:
      Path2D([
          Start(-12, 2), LineTo(-8, 2), LineTo(-8, 6),
          LineTo(-12, 6, radius=1), Close(),
      ])

  key = sketch.extrude(length_mm)
  plate = plate + key
  plate = plate.linear_pattern(
      key, count=copies_count, spacing=pitch_mm, direction=Axis.X
  )
  ```

  The result is one solid with three keys, including the original.
  Count and pitch remain editable after saving and reopening in SolidCraft.

- **Fixed:** Supported separately moved or drafted tools can be joined
  to a solid and their join repeated in a linear row. The original tool
  is consumed, not retained as another body. This requires start
  alignment, no reversal and no omitted instances.

  Select the newly applied join immediately after adding the feature.
  Earlier joins after intervening operations, existing group and mirror
  restrictions and Boss patterns are outside this correction. Other
  seed and pattern-mode combinations are not yet independently measured.

  Public method signatures and neutral IR remain unchanged. Existing
  model source needs no migration. SolidCraft 0.61.0 remains pinned.

### Dependencies and delivery

- Python 3.12 or later; SolidCraft 0.61.0, supplied separately.
- Wheel and source distribution with SHA-256 checksums. MitCAD remains experimental.

## [0.2.0] - 2026-12-21

Second packaged release, based on the accepted Stable S0185 milestone and
subsequent reviewed changes. The individual S0138–S0185 entries below
retain the detailed feature history and limitations.

### Public API and behavior

- **Added:** Parametric extrusion intervals, reference-plane start and end
  limits, open-ended support cuts and To Next. Use the supported
  `Sketch.extrude(...)`, `Shape2D.extrude(...)` and `ToObject` contracts.
- **Added:** Linear and rectangular pattern distance modes, including
  count/extent, cyclic spacing lists and supported end-station placement.
  Feature repeats, mirrors and supported omission retain their authored
  identities through saved edits.
- **Added:** Selected-face Draft, named straight-profile flank selection,
  linked component linear patterns, multi-body cutting, supported Scale
  and Split compositions, independent lettering and blind hole drill points.
- **Fixed:** Editable slot dimensions and polygon positions, selected
  hole/cut rim and revolution edge treatments, and drawing view behavior.
  SolidCraft now determines direction for supported `Hole.at(...)` calls
  without an explicit direction, including supported boundary entries.

### Compatibility

- **Changed:** Common shape, sketch and component construction contracts
  preserve authored object and operation identity. Ordinary existing
  modeling calls retain their documented behavior; consumers using
  explicit imports or serialized IR must review the changes below.
- **Changed:** Sketch path construction now uses `PathBuilder` and `Path2D`
  for both open and closed paths. The existing `Sketch.chain(...)` modeling
  method remains available. Replace explicit imports of `SketchChain` and
  `OpenSketchChain` with the applicable new types.
- **Changed:** Sketch patterns return `OperationReference`; selected or
  excluded profiles are represented by `ProfileSelection`. Existing
  `select(...)` and `exclude(...)` modeling calls remain available. Replace
  explicit imports of `SketchPattern` and `SketchProfileSelection`.
  Direct consumers of serialized IR must account for open paths in the
  entity list and operation-index references with `kind: operation`.

- **Changed:** `Hole.at(x, y, z)` with omitted `direction` delegates
  drilling direction and entry validity to SolidCraft in both Desktop and
  headless execution. The same applies to CounterboreHole, CountersinkHole
  and ThreadedHole. Existing valid model source, explicit directions and
  face-relative `on(...)` placement are unchanged. Supported edge, corner
  and curved-surface entries no longer require a unique planar interior.
  A partial bore is possible at a material boundary. Use an explicit
  direction to select a drilling axis. SolidCraft refusals are reported.
  No model-source migration is required.

  ```python
  from cbpf import Box, Hole

  plate = Box(60, 40, 10)
  model = plate + Hole(d=6).at(30, 0, 5)
  ```

  This example removes half of a through-hole at the plate edge.
  CBPF models with simple holes at edges, corners and curved surfaces,
  or enlarging an existing bore, have been measured in headless
  SolidCraft 0.61.0. Invalid off-surface positions are still refused.
  The unchanged catalog Bracket runs on Windows and Linux Desktop,
  including saved parameter edits. A recess or threaded hole at a boundary also
  depends on whether SolidCraft can build that particular geometry.

### Internal implementation

- **Changed:** Common 2D and 3D geometry contracts retain authored
  operations and object identity. Sketch and Component construction have
  temporary scopes separate from completed definitions. Solid operations
  share typed construction and registration functions; linked occurrences
  retain their original definitions. Retired internal modules are not
  compatibility aliases. No new CAD capability or runtime upgrade.

### Known limitations

- **Known limitation:** Point-selected shell-floor `Boss.on(...)`
  still requires exact face membership. SolidCraft Desktop 0.61.0 and
  0.62.0 return viewport observations for the exact ray request, which
  cannot establish that membership. The resulting Boss failure has not
  yet been reproduced on Desktop; the query mismatch is confirmed.

### Dependencies and delivery

- **Changed:** Qualified SolidCraft CLI 0.61.0, supplied separately
  (repository runtime image v0.3.14). Existing saved models and drawings
  are not guaranteed compatible with older SolidCraft versions.
- Python 3.12 or later; no mandatory Python dependencies. MIT license.
  MitCAD remains experimental. General public sketch constraint authoring,
  arbitrary operation combinations and complete production Forge parity
  are not established.
- Wheel and source distribution, verified in separate clean environments,
  with SHA-256 checksums.

### Documentation

- **Changed:** The model authoring guide now follows design intent,
  parameters, coordinate frames, sketches, solid features, assemblies
  and verification in thirteen chapters. Detailed API contracts and
  executable examples remain separate.
- Current API reference and Stable milestone history through S0185.

## [Step 0198] - 2027-01-02

### Public API and behavior

- Name a finite sketch join using the existing feature context and select
  its exposed end rims with `Edges.from_operation(name, faces=(...))`.
  Multiple exact cap pieces from one patterned sketch are supported.
  The attachment boundary is excluded. No new selector parameter.

## [Step 0197] - 2027-01-02

### Public API and behavior

- Select the original and mirrored entrance rims of an applied named sketch
  cut with `Edges.from_operation(name, faces=(...), include_repeated=True)`.
  The selected cardinal faces must be adjacent to the cut; unrelated faces and
  blind floors are excluded. The default retains the original-only selection.
  Direct single-source feature mirrors are supported; other repeats remain
  outside this step.

## [Step 0196] - 2027-01-02

### Public API and behavior

- **Fixed:** A finite unnamed sketch extrusion selected alone for feature
  mirroring can be joined or cut at an editable sketch position or scalar
  `start_offset` without creating an auxiliary start plane. For example,
  `tool = sketch.extrude(5, start_offset=12)`, followed by
  `body = (body - tool).mirror(Plane.XZ, source=tool)`.
  Existing grouped feature and independent-tool histories remain unchanged.
  No source migration is required.

## [Step 0195] - 2027-01-01

### Public API and behavior

- **Fixed:** Apply a finite detached patterned sketch to an existing body
  with one extrusion join or cut, retaining the editable sketch pattern.

## [Step 0194] - 2027-01-01

### Public API and behavior

- **Fixed:** Join a finite sketch containing several separate closed regions
  to one existing body using `body + sketch.extrude(40, dir=Direction.BOTH)`.
  The full sketch is extruded into the receiver without separate tool bodies.
  Independent multi-body creation is not added. No source migration.

## [Step 0193] - 2027-01-01

### Public API and behavior

- **Added:** `Component.with_drawing(title_block_style="iso-7200")`
  selects the full ISO 7200 title block, including identification number
  and document status cells. Existing default, built-in and compact
  choices remain unchanged. Drawings that need these cells should select
  the ISO 7200 block explicitly.

## [Step 0192] - 2027-01-01

### Public API and behavior

- **Fixed:** `Shape3D.mirror(Plane.YZ, source=[...])` now accepts a
  complete consecutive group of applied joins followed by cuts, including
  joins and cuts that consume separate solid tools. The original and
  reflected features remain on the same body. Select every operation in
  the group; unrelated or missing operations remain unsupported.
- No change to public signatures or existing models is required.
  Other mirror and pattern scope is unchanged.

## [Step 0191] - 2027-01-01

### Runtime compatibility

- **Changed:** SolidCraft 0.79.0 with Docker v0.3.21.
- **Fixed:** A supported applied rectangular pattern or base sheet
  feature in a later component no longer fails solely because SolidCraft
  reports an unchanged body from an earlier component. CBPF reads the
  evaluated feature effects and checks component and body identity before
  reconciling the reply. Actual unexpected effects still fail.

Existing public modeling signatures, neutral IR and independent geometric
limits are unchanged. Drawing title-block selection and the clevis group
mirror are separate open changes.

## [Step 0190] - 2027-01-01

### Public API and behavior

- **Added** `profile.sweep(path=guide, scale=1)` carries a closed
  section along an open sketch. Use a straight line or a line with
  a tangent arc. A scale of 2 doubles both dimensions at the end.
- **Added** `guide.pipe(d=10)` makes a solid rod. Add `wall=2` for
  a 6 mm bore with the same 10 mm outside diameter.
- **Added** `Coil` winds circular wire and `section.coil` winds a
  custom radial profile around Z. Choose two of `height`, `pitch` and
  `turns`. Fractional turns are allowed. Height measures helix rise.
  Existing models need no changes.

```python
from cbpf import Coil

# The centerline rises 24 mm. The wire spans 26 mm in Z.
spring = Coil(d=40, section_d=2, pitch=8, turns=3)
```

## [Step 0189] - 2027-01-01

### Runtime compatibility

- **Changed:** Update the SolidCraft runtime to 0.77.0, using Docker
  v0.3.20. Existing Python modeling signatures and neutral IR remain
  unchanged.
- **Fixed:** For supported two-piece convex Split operations, determine
  the positive and negative pieces from their positions relative to
  the cutting plane. SolidCraft 0.77.0 initially assigns the original
  body name to the largest piece, which need not be the positive side.
  Explicit side selection, independent relative moves and subsequent
  saved parameter edits retain their intended orientation.

The existing scope restrictions and geometric tolerances are unchanged.
No model-source migration is intended. Compatibility with older
SolidCraft saved-file formats is not established.

## [Step 0188] - 2026-12-27

### Runtime compatibility

- Upgrade SolidCraft from 0.61.0 to 0.74.0 using the published Docker
  runtime v0.3.16. Existing CBPF modeling signatures and neutral IR
  are unchanged. No model-source migration is intended.
- Saved scale edits still reject nonpositive factors and the exclusive
  range endpoints. SolidCraft now distinguishes the range diagnostic.
- Invalid rounded-corner edits report a command error; the rejection
  and original geometry are checked. Valid corner edits retain the
  existing independent geometry checks.
- Fixed grid profile selections retain their original curve identities.
  When one of two selected curves is deleted, SolidCraft 0.74.0 warns
  that it omits that region. The remaining selected bore is preserved,
  and no other curve is selected in its place. The warning, exact
  identities and measured volume are checked after reopening.

No geometry tolerances have been relaxed. Compatibility of saved
0.74.0 models with older SolidCraft versions is not established.

## [Step 0187] - 2026-12-27

### Public API and behavior

- **Fixed:** Applied feature patterns and feature mirrors share the
  same exact operation and native feature-span selection. The tool's
  original geometry type is no longer a group-admission criterion.
  A selected join and its dependent cut can be repeated together
  on the same solid. Rectangular groups and feature mirrors have
  been exercised with cylinder, box and detached sketch extrusion
  joins. A rectangular group can also select an earlier cut and an
  immediate box join. The immediate box join can be mirrored or
  repeated after a later unrelated cut. A consuming named extrusion
  cut and its own default linear row can be mirrored without a
  Draft-specific rule.

- **Fixed:** A direct two-section Loft join or cut can be selected
  in an editable centered linear row. For example:

  ```python
  from cbpf import Anchor, Box, Loft, Rectangle2D, Sketch

  copies_count = 2
  pitch_mm = 20
  plate = Box(100, 60, 10, anchor=Anchor.BOTTOM)

  with Sketch("Foot", offset=10) as foot:
      Rectangle2D(8, 8)
  with Sketch("Tip", offset=15) as tip:
      Rectangle2D(4, 4)
  key = Loft([foot, tip])

  plate = plate + key
  plate = plate.linear_pattern(
      key, count=copies_count, spacing=pitch_mm, alignment="center"
  )
  ```

  Count includes the original. Center alignment keeps the original
  fixed and places the extra copy of an even row on the positive side
  unless reversed. The exact Loft feature, volume and stations are
  checked after saving, reopening and changing count and pitch.

### Compatibility and limitations

- Public method signatures and neutral IR remain unchanged. SolidCraft
  0.61.0 remains pinned.
- Ordinary body-pattern Boolean tools, symbolic primitive placement
  and shell face mapping retain their existing bounded capabilities.
  The generic composition layer no longer uses their geometry rules
  to admit repeat sources. Unmeasured combinations and Boss patterns
  are not claimed. The exact clamp consumer remains separate.

## [Step 0186] - 2026-12-26

### Public API and behavior

- **Fixed:** `Shape.linear_pattern(source, ...)`,
  `rectangular_pattern(source, ...)`, `circular_pattern(source, ...)`
  and `path_pattern(source, ...)` select the immediate applied join
  using the operation that added material to the receiving solid.
  Previously, some joins were rejected because of the geometry of the
  tool used to create the feature.

  Linear rows support joined boxes, cylinders and finite straight or
  rounded closed Path2D sketch extrusions on a displaced sketch plane.
  Direct cylindrical joins are also verified in rectangular, circular
  and path patterns.

  For example, add one rounded key to a plate and repeat it along X:

  ```python
  from cbpf import Anchor, Axis, Box, Close, LineTo, Path2D, Plane, Sketch, Start

  copies_count = 3
  pitch_mm = 15
  length_mm = 6

  plate = Box(100, 60, 2, anchor=Anchor.BOTTOM, name="Plate")

  with Sketch("Key", plane=Plane.YZ, offset=-20) as sketch:
      Path2D([
          Start(-12, 2), LineTo(-8, 2), LineTo(-8, 6),
          LineTo(-12, 6, radius=1), Close(),
      ])

  key = sketch.extrude(length_mm)
  plate = plate + key
  plate = plate.linear_pattern(
      key, count=copies_count, spacing=pitch_mm, direction=Axis.X
  )
  ```

  The result is one solid with three keys, including the original.
  Count and pitch remain editable after saving and reopening in SolidCraft.

- **Fixed:** Supported separately moved or drafted tools can be joined
  to a solid and their join repeated in a linear row. The original tool
  is consumed, not retained as another body. This requires start
  alignment, no reversal and no omitted instances.

  Select the newly applied join immediately after adding the feature.
  Earlier joins after intervening operations, existing group and mirror
  restrictions and Boss patterns are outside this correction. Other
  seed and pattern-mode combinations are not yet independently measured.

  Public method signatures and neutral IR remain unchanged. Existing
  model source needs no migration. SolidCraft 0.61.0 remains pinned.

## [Step 0185] - 2026-12-19

### Public API and behavior

- **Added:** Existing named edge selectors identify surviving circular
  edges generated by off-axis vertices of a full-turn contour revolve.
  For example, `Edges.between("bottom", "stem")` selects the exact
  original outer ring, not an adjacent bore rim. No new selector is
  needed. Partial turns, axis vertices, interrupted rings and
  extrusion-cap selectors on revolutions are outside this scope.

  ```python
  from cbpf import Axis, Edges, Polygon2D, Sketch

  with Sketch() as section:
      Polygon2D([("a", (0, 2)), ("b", (10, 2)),
                 ("c", (10, 5)), ("d", (0, 5))])
  ring = section.revolve(axis=Axis.X)
  model = ring.chamfer(1, edges=Edges.from_vertices("d"))
  ```

  The 1 mm chamfer affects the outside of the ring, leaving the bore rim
  unchanged.

### Internal model and compatibility

- **Changed:** Solid creation and applied operations now share one
  authored operation and operand model. Shape, sketch and component
  histories preserve the original operation identities. The SolidCraft
  planner uses the same authored sources and shared material-result
  contracts instead of separate selection histories. Existing public
  modeling signatures remain unchanged.

- **Removed:** The five internal backend forwarding modules for execution,
  references, MCP sessions and the two stub transport paths. Direct internal
  imports must use `cbpf.backend.core.execution`, `references`, `mcp_session`
  and `stub_connector` within `cbpf.backend.core`. The public package exports
  and model authoring behavior are unchanged.

- **Changed:** Internal `SketchGeometricConstraintIR` uses `references`
  for its typed address tuple and the common `operands()` inspection
  method. Direct positional construction and serialized relationship
  keys are unchanged. No public constraint API is introduced.

- **Removed:** The internal `PrimitiveIR` alias. Use `PrimitiveGeometryIR`
  from `cbpf.ir.primitives3d.primitive` for the common analytic contract.
  Associated scale points are resolved by the original geometry and
  transformation operations; public model authoring is unchanged.

- **Changed:** Applied Pattern and Mirror use one ordered operation
  reference collection. Removed the filtered cut/revolve index and
  alternative Pattern selector fields. Public model source keeps
  the existing Pattern signatures and Feature handles. Code that
  constructs internal BodyPatternIR directly must use
  `operation_refs=(offset,)` for one selected operation or a tuple
  of offsets for several. The offset refers to the complete receiver
  history, newest first. No compatibility alias is retained.

## [Step 0184] - 2026-12-16

### Public API and behavior

- **Added:** All four Hole constructors accept `tip_angle_deg` for blind
  drilling. The depth measures the cylindrical bore; the drill point
  extends beyond it by radius / tan(half angle). Omission preserves
  the flat bottom. An included angle of 180 degrees is also flat.
  Through-all holes do not accept a point angle.

  ```python
  from cbpf import Box, Hole

  stock = Box(40, 40, 40)
  model = stock + Hole(d=10, depth=20, tip_angle_deg=118).on(stock.top)
  ```

  The point adds approximately 3.004 mm to the 20 mm bore depth.
  The angle can be an editable parameter.

## [Step 0183] - 2026-12-16

### Public API and behavior

- **Added:** `Shape2D.extrude()` and `Sketch.extrude()` accept
  independently editable signed interval endpoints. Existing scalar,
  symmetric and literal interval calls remain valid. A zero-initial
  parameter remains editable.

  ```python
  from cbpf import Circle2D, Parameter, Sketch

  back_mm = Parameter("back_mm", 4)
  front_mm = Parameter("front_mm", 10)
  with Sketch("Profile") as sketch:
      Circle2D(d=10)
  model = sketch.extrude((-back_mm, front_mm))
  ```

- **Added:** `Sketch.extrude()` accepts an open side (`None` in the
  interval) on an exact support cut. The existing `through_all=True`
  spelling is unchanged. For plane-dependent limits, use
  `ToObject(plane, offset=0)` as either interval endpoint. The
  `start_offset` and `from_object` keywords control the start of
  a finite extrusion. `to_next=True` selects the next body in one
  direction for a new solid or explicit receiver cut.

  ```python
  from cbpf import Circle2D, Parameter, Plane, Sketch, ToObject

  height_mm = Parameter("height_mm", 20)
  upper = Plane.XY.move(z=height_mm)
  with Sketch("Profile") as sketch:
      Circle2D(d=10)
  model = sketch.extrude((0, ToObject(upper, offset=2)))
  ```

  No migration of existing model source is required.

### Known limitations

- Reference starts and ends use supported parallel reusable planes;
  arbitrary body-face end selection and occurrence references are not
  included. Open ends remain exact support cuts, and To Next does not
  implicitly join material. New modes do not extend taper, independent
  lettering, sheet-specific or fixed-participant cut eligibility.

## [Step 0182] - 2026-12-16

### Public API and behavior

- **Added:** Shape and Sketch rectangular patterns support independent
  distance modes per axis. Each axis uses count-spacing, count-extent,
  count-spacing-list or spacing-extent, optionally including the end
  station. Existing scalar spacing broadcast remains compatible.

  ```python
  from cbpf import Box

  model = Box(5, 5, 5).rectangular_pattern(
      count=(5, None),
      spacing=(None, 30),
      spacing_list=([10, 20, 30], None),
      extent=(None, 80),
      copy_at_end=(False, True),
  )
  ```

- **Changed:** Applied feature omission and explicit Sketch circle
  suppression support independent two-axis modes. Solid omission retains
  logical slots through parameter edits; Sketch construction status stays
  with surviving curve identities, not retired and recreated curves.

### Known limitations

- Existing initial product limit and automatic suppression restrictions
  remain. No occurrence distance, extrusion extent, runtime or MAIN
  expansion.

## [Step 0181] - 2026-12-16

### Public API and behavior

- **Added:** Shape and Sketch linear patterns accept a positive cyclic
  `spacing_list` with count, or positive spacing and extent without count.
  Optional `copy_at_end=True` adds a final station at the extent when
  necessary. Existing signed count-spacing and count-extent forms remain.
  Authored expressions, alignment and reversal are retained.

  ```python
  from cbpf import Box

  model = Box(5, 5, 5).linear_pattern(count=5, spacing_list=[10, 20, 30])
  ```

- **Changed:** Applied linear feature omission also supports count-extent
  and the new distance forms, retaining the original logical slot
  identities through saved edits. Sketch profile selection resolves
  observed nonuniform stations without inferring a uniform pitch.

### Known limitations

- Independent two-direction modes and occurrence distance options remain
  separate contracts. Sketch automatic suppression remains restricted
  to ordinary count-spacing. No runtime or production SCPF change.

## [Step 0180] - 2026-12-16

### Internal architecture

- **Changed:** Share the existing ordered Move source and rigid datum
  history rules. Keep literal placement, exact retained material roles,
  symbolic offsets and reference resolution behavior.
- **Fixed:** Direct symbolic Move authoring refuses terminal joint
  results consistently with ordinary Shape authoring.
- **Changed:** Applied Pattern and Mirror planning share the existing
  target/tool binding check while retaining their separate validated
  consuming exceptions. No new modeling mode, public signature or
  runtime requirement.

## [Step 0179] - 2026-12-15

### Public API and behavior

- **Fixed:** `Sketch.rectangular_pattern(..., suppress=...)` rejects
  the original circle's initial physical grid index during model
  definition for all supported alignments, reversal and signed pitches,
  rather than deferring some invalid requests to execution. Suppression
  of generated circles and profile selection of the original are
  unchanged. No valid model-source migration is required.

### Internal architecture

- **Changed:** Shape, Sketch and root Component patterns share the
  existing original-inclusive count and spacing validation and first-axis
  SolidCraft quantity fields. Existing linear and rectangular count-spacing
  operations use the same signed nonzero pitch contract, including
  Shape and root Component. Negative spacing reverses physical travel
  without changing the authored reversal or exact source. Count/extent,
  path spacing, symbolic expressions and result identities are preserved.
  No model-source migration or new pattern mode.

## [Step 0178] - 2026-12-15

### Internal architecture

- **Changed:** Component and Occurrence share the existing placement
  methods, including copy, child and datum selection, joints, alignment,
  surface placement and rigid transforms. The public operation signatures,
  exact occurrence identity, placement order and supported geometry are
  unchanged. No model-source migration is required.

## [Step 0177] - 2026-12-15

### Internal architecture

- **Changed:** Existing Scale, Split and ordered material transformation
  continuation rules share one policy across authoring, owner validation
  and SolidCraft planning. Planned and executed scalar, complete-set
  and fixed-participant operands share their binding route. Existing
  supported operations, public syntax, geometry and model-source
  compatibility are unchanged; no additional geometry combinations
  are enabled.

## [Step 0176] - 2026-12-15

### Public API and behavior

- **Added:** `Shape.linear_pattern(..., count=..., extent=...)` and
  `Sketch.linear_pattern(..., count=..., extent=...)` distribute the
  original and its copies over a fixed first-to-last distance in
  millimeters. Specify either spacing or extent, not both. Both
  count and extent may be parameter expressions; count one keeps
  an editable original-only pattern. Existing spacing syntax,
  source selection, alignment and reversal are unchanged.
  Extent with explicit omission or automatic suppression is not
  supported yet. No model-source migration is required.

  ```python
  from cbpf import Box

  model = Box(10, 6, 4).linear_pattern(count=4, extent=90)
  ```

## [Step 0175] - 2026-12-15

### Internal implementation

- **Changed:** `Shape.scale(...)`, `Shape.split(...)`, relative Move
  of a retained Split result and fixed-participant `cut(...)` share
  material effect and ownership validation. Existing geometry, supported
  composition and diagnostic behavior are unchanged. No model-source
  migration is required.

## [Step 0174] - 2026-12-15

### Internal implementation

- **Changed:** `Shape.move(...)`, `Shape.scale(...)`, `Shape.split(...)`,
  joint `cut(...)` and Boolean applications reuse the same authoring
  commit. Material ownership and role accounting share the existing
  neutral analysis with backend planning. Inspection avoids repeatedly
  serializing the same Move history. Failed registration restores the
  prior roots and feature capture. Public modeling syntax and supported
  geometry remain unchanged; no source migration is required.

## [Step 0173] - 2026-12-15

### Internal implementation

- **Changed:** Ordinary and role-selected relative body moves share the
  same command-planning implementation and exact material-result binding.
  Existing `Shape.move(...)`, Split side access, Scale and other public
  modeling behavior are unchanged. No model-source migration is required.
  The current backend capability limits remain unchanged.

## [Step 0172] - 2026-12-15

### Public API and behavior

- **Added:** A complete Box partition exposes its oriented sides through
  `Shape.positive` and `Shape.negative`. Move either side independently
  with literal distances or editable expressions; the sibling remains.
  Both side histories refer to one partition feature.

  ```python
  from cbpf import Box, Plane

  parts = Box(20, 8, 6).split(Plane.YZ)
  left = parts.negative.move(x=-15)
  right = parts.positive.move(x=15)
  ```

  Use implicit model roots to preserve both sides. Reading a side does not
  consume material. Stale and incomplete selections are refused. Existing
  complete partitions and explicit Keep modes require no source migration.

### Known limitations

- Independent sides support Box and relative Move history within one
  contiguous owner-local solid group. Rotation, Boolean operations,
  Scale, general concave side membership and MitCAD remain unsupported.

## [Step 0171] - 2026-12-15

### Public API and behavior

- **Changed:** A Box partition retained with `Keep.POSITIVE` or
  `Keep.NEGATIVE` supports ordered relative `Shape.move(...)` calls.
  Use literal distances or editable parameter expressions. Each managed
  Move preserves the retained side and its independent operation identity.

  ```python
  from cbpf import Box, Keep, Parameter, Plane

  distance = Parameter("move_mm", 15, unit="mm")
  model = Box(20, 8, 6).split(Plane.YZ, keep=Keep.POSITIVE)
  model = model.move(y=distance).move(z=10)
  ```

  The same composition works inside supported shared component
  definitions before occurrence placement. No new method signatures or
  model-source migration are required.

### Known limitations

- `Keep.BOTH` remains terminal. Independent side access, rotation,
  Scale, Boolean operations and other downstream geometry or datum
  references remain unsupported on retained results. General concave
  side membership remains unsupported.

## [Step 0170] - 2026-12-15

### Public API and behavior

- **Added:** `Shape.split(plane, keep=Keep.BOTH)` accepts the
  keyword-only `keep` argument. `Keep.POSITIVE` retains material on
  the side pointed to by the oriented plane normal; `Keep.NEGATIVE`
  retains the opposite side. The default `Keep.BOTH` preserves
  the complete partition and existing model behavior.

  ```python
  from cbpf import Box, Keep, Plane

  stock = Box(20, 8, 6)
  model = stock.split(Plane.YZ.move(x=2), keep=Keep.POSITIVE)
  ```

  This example retains the 384 mm³ portion on the positive side
  of the plane at x=2 mm. Plane offsets, orientation and supported
  source dimensions remain editable, including in shared component
  definitions before occurrence placement. No model-source migration
  is required.

### Known limitations

- One-sided retention supports exclusive unannotated Box geometry
  and supported relative Move histories. General concave side
  membership and independent side references remain unsupported.
  At this milestone every Split result is terminal, even when only
  one body is retained. Complete partition behavior is unchanged.
  MitCAD execution is not supported.

## [Step 0169] - 2026-12-15

### Public API and behavior

- **Added:** `ScalePivot.center()` and `ScalePivot.vertex(anchor)`
  select a receiver-relative material point for `Shape.scale(..., origin=...)`.
  Center selection follows the current bounds of Box, Sphere, Cylinder
  and ring Torus. Vertex selection follows an original Box material
  corner through ordered moves, rotations and scales. The fixed XYZ
  origin form and default remain unchanged.

  ```python
  from cbpf import Anchor, Box, ScalePivot

  stock = Box(20, 10, 4, anchor=Anchor.FRONT_BOTTOM_LEFT)
  model = stock.scale(0.5, origin=ScalePivot.vertex(Anchor.BACK_TOP_RIGHT))
  model = model.scale((2, 1, 1), origin=ScalePivot.center())
  ```

  The selected points remain associated with the receiver when earlier
  parameters change. Definition-local construction precedes occurrence
  placement. No model-source migration is required.

### Known limitations

- Associated Cone centers, non-Box vertices, external-body selectors,
  dynamic result sets and downstream geometry remain unsupported.
  Derived rotation-origin expressions exceeding the SolidCraft limit
  of 4096 characters are refused before geometry execution.

## [Step 0168] - 2026-12-14

### Public API and behavior

- **Changed:** Fixed-point `Shape.scale(...)` and the established ordered
  scale, move and rotation chain accept Box, Cylinder, Sphere, Cone and
  ring Torus sources. Primitive dimensions, anchors and axes remain
  authored; the resulting geometry is transformed affinely.

  ```python
  from cbpf import Sphere

  model = Sphere(6).scale((2, 0.5, 1))
  ```

  No public signature change is required. Associative pivots, arbitrary
  source histories and downstream geometry remain unsupported.

## [Step 0167] - 2026-12-14

### Public API and behavior

- **Changed:** Fixed-point `Shape.scale(...)` now composes with ordered
  relative moves, rotations and additional scales on a stable box
  history. Rotation uses the transformed authored origin and retains
  scale and position parameter expressions.

  ```python
  from cbpf import Box

  model = Box(6, 4, 8).move(x=10).scale(1.5).move(y=4).rotate(z=90)
  ```

  No public signature changes or model migration are required.
  Other geometry consumers, associative pivots, external references
  and dynamic material sets remain unsupported.

## [Step 0166] - 2026-12-14

### Public API and behavior

- **Added:** `Shape.scale(factor, origin=(0, 0, 0))` scales a box
  uniformly or independently along owner-local XYZ axes. Positive
  dimensionless factors can contain parameter expressions. Factor one
  retains an editable scale feature.

  ```python
  from cbpf import Box

  model = Box(20, 10, 4).scale((2, 0.5, 1))
  ```

  The result is a 40 by 5 by 4 mm body. No existing model migration
  is required.

### Known limitations

- The initial supported source is a box with relative moves, and the
  scale result is terminal. Associative pivots, later geometry
  operations, arbitrary histories, metadata, configuration, dynamic
  result sets and MitCAD execution are not yet supported.

## [Step 0165] - 2026-12-14

### Public API and behavior

- **Added:** `Shape.split(plane)` authors a complete material partition
  using a standard or transformed owner-local plane. The source is consumed
  and all resulting solids are retained.

  ```python
  from cbpf import Anchor, Box, Plane

  model = Box(20, 8, 6, anchor=Anchor.BOTTOM).split(Plane.YZ)
  ```

### Known limitations

- The result is terminal. Side selectors, keep modes, subsequent
  scalar geometry, arbitrary histories and MitCAD execution are not
  supported by this first implementation.

## [Step 0164] - 2026-12-14

### Public API and behavior

- **Added:** `Component.linear_pattern(count=..., spacing=..., direction=Axis.X)`
  produces an editable row of linked occurrences of the same component
  definition. The count includes the original. Each placement retains
  the source orientation; direction is in the parent coordinate frame.

  ```python
  from cbpf import Axis, Box, Component, Parameter

  count = Parameter("count_n", 3, unit="")
  pitch = Parameter("pitch_mm", 15, unit="mm")
  with Component("Part") as part:
      Box(6, 4, 4)
  model = part.linear_pattern(count=count, spacing=pitch, direction=Axis.X)
  ```

  Three linked placements at 15 mm intervals share one definition.
  The count and pitch remain editable, including count one. A named
  root assembly can be repeated as one unit. Selecting the original
  component instead of the pattern selects only its original placement.
  Existing explicit copy and placement signatures are unchanged.

### Known limitations

- **Known limitation:** One terminal pattern of a completed root
  component or named root assembly is supported in SolidCraft.
  Linked or nested occurrence sources, later source placement or
  copying, individual member selection, joints, relative placement,
  configuration, pattern composition, drawings and exploded views
  of the pattern are not supported. MitCAD execution is not supported.

## [Step 0163] - 2026-12-14

### Public API and behavior

- **Added:** `cut(targets=(a, b, ...), tool=cutter)` applies one
  cutting operation to two or more distinct independent shapes
  in the same owner, without joining them. Unselected shapes are
  unchanged even if the tool intersects them.

  ```python
  from cbpf import Anchor, Box, Rectangle2D, Sketch, cut

  a = Box(5, 5, 10, anchor=Anchor.BOTTOM).move(x=-10)
  b = Box(5, 5, 10, anchor=Anchor.BOTTOM).move(x=10)
  with Sketch("Cutters") as sketch:
      Rectangle2D(30, 7)
  model = cut(targets=(a, b), tool=sketch.extrude(2))
  ```

  Each remaining block is 200 mm³. SolidCraft supports independent
  Boxes and Z-axis Cylinders with supported relative moves, and an
  untransformed positive finite default XY rectangle/circle extrusion.
  Selected bodies may split or disappear, and valid saved parameter
  edits can restore material in root or linked component definitions.
  The existing `a - cutter` behavior is unchanged; no migration.

### Known limitations

- **Known limitation:** The joint result cannot be used for further
  geometry, single-body references, naming, configuration or
  presentation, even if only one body remains. Prior cardinality-changing
  target histories, cross-owner cuts, nondefault cutter profiles and
  annotated components are not supported. MitCAD execution is not
  supported.

## [Step 0162] - 2026-12-14

### Public API and behavior

- **Added:** An ordinary `Shape.circular_pattern(count=..., angle=...)`
  can repeat the entire original and generated body set of a preceding
  `Shape.rectangular_pattern(count=..., spacing=...)`. Omit the
  applied-feature selector.

  ```python
  from cbpf import Box, Parameter

  nx = Parameter("nx_count", 1)
  copies = Parameter("outer_count", 3)
  sweep = Parameter("sweep_deg", 180)
  seed = Box(6, 6, 6, name="Seed").move(x=60, y=5, z=3)
  grid = seed.rectangular_pattern(count=(nx, 2), spacing=(14, 16))
  model = grid.circular_pattern(count=copies, angle=sweep)
  ```

  The complete set follows saved source counts, pitch and dimensions and
  the outer count and signed angle. The measured SolidCraft scope is an
  exclusive unannotated root-owned producer, positive Z, start alignment,
  without omission or reversal. The existing signatures and existing
  scalar or applied-feature behavior are unchanged. No migration needed.

### Internal implementation

- **Fixed:** A consumed or partially consumed material result cannot
  regain ownership merely because a later result uses the same body
  handle. Material ownership and historical feature identity are
  tracked separately. Empty material remains distinct from an operation
  that produces no material result.

### Known limitations

- **Known limitation:** The complete set is not a scalar body even
  when it contains only one member. Persistent individual-member
  references, arbitrary set transforms, component-local set repetition
  and joint cuts are not part of this step.

## [Step 0161] - 2026-12-13

### Public API and behavior

- **Added:** Use an ordinary `Shape.rectangular_pattern(count=..., spacing=...)`
  of a cylinder with parameter-dependent relative placement as the right
  operand of `+`, `|` or `-`.

  ```python
  from cbpf import Anchor, Box, Cylinder

  length_mm = 60
  inset_mm = 10
  plate = Box(length_mm, 40, 5, anchor=Anchor.BOTTOM)
  seed = Cylinder(d=6, h=4, anchor=Anchor.BOTTOM).move(
      x=-length_mm / 2 + inset_mm, y=-8, z=3,
  )
  tools = seed.rectangular_pattern(count=(2, 2), spacing=(20, 16))
  model = plate + tools
  ```

  One exclusive unnamed and unannotated cylinder move chain, default XY,
  start alignment, no reversal or omission. Counts, pitch, placement and
  size remain editable, including count one. Connected join or one
  remaining cut solid; independently reused tools and selecting the
  composite as one feature remain unsupported. Existing models need no
  changes. Full primary acceptance and exact immutable snapshot verified.

## [Step 0160] - 2026-12-13

### Public API and behavior

- **Added:** `Shape.rectangular_pattern(source, ...)` can repeat the
  immediate applied join of a cylinder placed by parameter-dependent
  relative moves.

  ```python
  from cbpf import Anchor, Box, Cylinder

  pcb_length_mm = 64
  plate = Box(pcb_length_mm + 18, 25, 2, anchor=Anchor.BOTTOM)
  post = Cylinder(d=8, h=2, anchor=Anchor.BOTTOM).move(
      x=-pcb_length_mm / 2 + 4, y=-0.5, z=2,
  )
  plate = plate + post
  model = plate.rectangular_pattern(
      post, count=(2, 1), spacing=(pcb_length_mm - 8, 12),
  )
  ```

  One exclusive unnamed and unannotated tool, default XY directions,
  start alignment, no reversal or omission. The original cylinder's
  position and dimensions remain editable, including count one.
  Grouped or named selection of the moved tool and symbolic ordinary
  patterned Boolean tools remain outside this extension. Existing
  ordinary joins and cutting patterns are unchanged; no migration.
  Measured on SolidCraft with both signed Z axes, count growth/shrink,
  saved position and size edits, and the BusPrint spacer and bore
  arrangement. No catalog migration.

## [Step 0159] - 2026-12-13

### Public API and behavior

- **Added:** Join an ordinary rectangular pattern of an extrusion
  attached to the exact receiving face.

  ```python
  from cbpf import Anchor, Box, Faces, Rectangle2D, Sketch

  plate = Box(60, 40, 5, anchor=Anchor.BOTTOM)
  with Sketch("Post", plane=plate.face(Faces.TOP)) as sketch:
      Rectangle2D(4, 6).move(-20, -10)
  post = sketch.extrude(4)
  posts = post.rectangular_pattern(count=(3, 2), spacing=(15, 20))
  model = plate + posts
  ```

  One literal rectangle or two concentric circles, positive one-sided
  extrusion, default XY grid, start alignment, no reversal or omissions.
  Height and grid quantities remain editable, including count one.
  No separate tool naming, sharing, taper, projections, explicit profile
  selection, other profile types or attached cutting patterns.
  Existing explicit applied patterns remain supported; no migration.
  Measured count, pitch, height and receiver-wall edits, including saved
  reopening and later cuts on the same component, passed.

## [Step 0158] - 2026-12-13

### Public API and behavior

- **Added:** An ordinary rectangular pattern of an unshared direct
  cylinder can be used as the right-hand operand of `+`, `|`
  or `-`. No separate applied feature selection is needed.

  ```python
  from cbpf import Anchor, Box, Cylinder

  plate = Box(60, 40, 5, anchor=Anchor.BOTTOM)
  seed = Cylinder(d=4, h=8, anchor=Anchor.BOTTOM).move(x=-20, y=-5, z=4)
  posts = seed.rectangular_pattern(count=(3, 1), spacing=(10, 20))
  model = plate + posts
  ```

  Count includes the original and remains editable at count one.
  The initial scope is one unnamed, unannotated, unshared direct
  cylinder with literal placement, start alignment, no reversal or
  omission and a single
  material receiver. Connected joins and cuts retaining one solid
  are supported; arbitrary disconnected, split
  or empty results, other tool families and independent reuse of
  the tool set remain outside this scope. The composite Boolean
  cannot itself be selected as one named or applied feature.
  Existing explicit applied patterns and standalone body patterns
  are unchanged. No consumer migration.

## [Step 0157] - 2026-12-13

### Public API and behavior

- **Added:** `Shape.linear_pattern(source, ...)` can repeat the
  immediate applied join of a direct drafted box or a supported
  straight-contour extrusion, keeping one receiver.

  ```python
  arm = arm + key
  arm = arm.linear_pattern(key, count=3, spacing=20, direction=Axis.Y)
  ```

  The drafted tool is the exact applied source, not a separate
  pattern of independent bodies. Count includes the original.
  This case supports start alignment, no reversal and no omissions.
- **Added:** `Shape.mirror(Plane.YZ, source=[cutter, base])` can
  reflect the original applied drafted cut and its own immediately
  following supported linear row together on the same receiver.

  ```python
  base = base - cutter
  base = base.linear_pattern(cutter, count=3, spacing=20, direction=Axis.Y)
  base = base.mirror(Plane.YZ, source=[cutter, base])
  ```

  The cut and generated row members remain editable as applied
  features. Other detached tool groups, standalone Draft repetition,
  other mirror planes for this new case and whole-body pattern
  consumption are not added. No existing model migration is required.
  The supported rows and mirror cases preserve the receiver through
  saved angle, pitch and count changes. Count one retains an editable
  original. Disconnected material, other new source and pattern modes,
  and the full consumer assembly are not established.

## [Step 0156] - 2026-12-13

### Public API and behavior

- **Added:** `Shape.draft(..., faces=...)` accepts straight original
  profile segment references as well as cardinal faces. This allows
  drafting an already inclined dovetail flank without tapering the
  top, bottom or all profile edges.

  ```python
  from cbpf import Axis, Direction, Plane, Polygon2D, Sketch

  with Sketch("Section", plane=Plane.YZ, offset=24) as section:
      Polygon2D([
          ("bottom", (-6, 0)), ("right_flank", (6, 0)),
          ("top", (3, 6)), ("left_flank", (-3, 6)),
      ])
  body = section.extrude(12, dir=Direction.NEGATIVE)
  model = body.draft(
      angle_deg=-5,
      faces=(body.segments["left_flank"], body.segments["right_flank"]),
      neutral_plane=Plane.YZ.move(x=24),
      pull=-Axis.X,
  )
  ```

  Named selection initially requires a direct one-sided extrusion of
  one straight, unrounded contour on a standard or offset sketch plane.
  References from another contour, raw strings, duplicate actual faces,
  patterned or constrained sketches, multiple regions and prior body
  operations are not supported. No model-source migration is required.
  The named flanks and four-face key are verified with closed volume,
  section measurements and saved edits. Applied Draft repetition remains
  outside this step.

## [Step 0155] - 2026-12-13

### Public API and behavior

- **Added:** `Shape.draft(angle_deg, *, faces, neutral_plane, pull=None)`
  tilts selected cardinal planar faces around a standard or translated
  neutral plane. Positive angles lean inward along the pull direction;
  negative angles lean outward. The section on the neutral plane keeps
  its original dimensions. The angle is in degrees and may be a parameter.
  Pull defaults to the plane normal; use an Axis or Vector parallel or
  opposite to it. Each selected face must identify one actual planar face.
  No existing model-source migration is required.

  ```python
  from cbpf import Axis, Box, Faces, Plane

  model = Box(20, 12, 6).draft(
      angle_deg=5,
      faces=(Faces.FRONT, Faces.BACK),
      neutral_plane=Plane.YZ.move(x=-10),
      pull=Axis.X,
  )
  ```

  This example narrows the two side faces while leaving the top and bottom
  horizontal. Raw point picks, inclined profile face selectors, rotated
  neutral planes and applied Draft repetition are not supported in this
  initial scope. SolidCraft can refuse angles or geometry that cannot be
  built. The documented rectangular example and signed parameter edits
  are verified in SolidCraft 0.61.0.

## [Step 0154] - 2026-12-12

### Internal implementation

- **Changed:** Distinguish single material results, terminal whole-body
  patterns and independent lettering, variable Boolean results, and
  removal in the command plan. A body pattern with count one remains
  terminal, just like a larger body pattern. Independent lettering also
  remains terminal. Existing scalar operands, applied feature patterns,
  modeling syntax and behavior are unchanged. Combining a whole-body
  pattern as an ordinary Boolean operand is not yet supported.
  No model-source migration is required.

## [Step 0153] - 2026-12-12

### Verification only

- **Verified:** Two original linked construction members can jointly constrain
  an independent receiving circle, retaining exact identities and separate
  material volumes through independent saved edits and reopen. Independent
  extrusion and revolution roots also retain their geometry and identities
  through radius edits, restoration and reopen. Existing modeling code and
  public signatures are unchanged; general related-sketch authoring remains
  unavailable through the public API.

## [Step 0152] - 2026-12-12

### Internal implementation

- **Added:** Associative construction references to original circles and
  straight contour segments from an earlier independent extrusion.
  Projected geometry remains linked, separate from authored material
  boundaries, and can control a receiving circle center through a
  point-on-curve constraint. Source and target sizes remain independently
  editable and the association survives saving and reopening. The current
  scope is direct extrusions on the same unshifted standard plane.
  Public modeling signatures are unchanged; general sketch constraint
  authoring is not yet available through the public API. No migration
  is required.

## [Step 0151] - 2026-12-12

### Internal implementation

- **Added:** Open related paths use the same three-point arc definition and
  validation as closed contours. Independent length, radius, signed sweep
  and tangent constraints retain exact adjacent endpoint identities.
  An open contour with a 262-degree return roll is verified as a sheet
  contour flange, including developed dimensions and saved sweep/radius
  edits. Existing fixed-endpoint tangent arcs and public modeling
  signatures are unchanged. Three-point open arcs require explicit related
  numeric seed intent; no consumer migration is required.

## [Step 0150] - 2026-12-12

### Internal implementation

- **Added:** Positive origin-relative X/Y driving coordinates, connected
  line/arc and arc/arc tangency, and point-on-line/arc/circle relations.
  The common sketch solver retains exact referenced point and curve identities.
  Independent radius, endpoint and profile dimensions survive saved edits,
  restoration and fresh construction of a revolved crown. Impossible geometry
  is refused. Signed or zero driving point coordinates and free-point merging
  remain unsupported. Public modeling signatures and existing coordinate-driven
  models are unchanged; no migration is required.

## [Step 0149] - 2026-12-12

### Internal implementation

- **Added:** Typed horizontal, vertical, coincident, parallel, perpendicular
  and equal sketch relationships on explicit solver seed geometry. The
  solver accepts line and point alignment, independent circle sizes,
  closed profiles and geometric-only sketches. Exact curve identities
  and saved parameter edits are verified. Point coincidence that merges
  underlying free points is explicitly refused until qualified. Existing
  coordinate-driven models and public signatures are unchanged; no
  catalog migration is needed.

## [Step 0148] - 2026-12-12

### Internal implementation

- **Added:** Typed driving length, radius, diameter, line angle and signed
  arc sweep on explicitly declared solver seed geometry. The related sketch
  uses exact curve and point references, explicit anchors and driving
  expressions. Parameter changes and reopened line, circle and arc/chord
  geometry are verified in SolidCraft. Public modeling signatures and
  existing coordinate-driven sketches are unchanged; no migration is needed.

## [Step 0147] - 2026-12-12

### Internal implementation

- **Added:** A shared internal sketch reference contract identifies original
  curves, connected vertices, arc and round-curve centers, and local sketch
  datums by exact authored ownership. Closed and open contours preserve
  shared endpoint identity. Foreign, ambiguous, generated or unsupported
  members are rejected. This prepares driving dimensions and geometric
  constraints; public modeling signatures, existing serialized sketches
  and CAD commands remain unchanged. No model migration is required.

## [Step 0146] - 2026-12-12

### Verification only

- **Verified:** A bottom-anchored component can combine stock chamfers,
  a revolved lead-in bore pattern, a named diagonal slot cut and chamfer,
  and recursive applied feature repetitions. Independent geometry checks
  cover eight slots, four bores and a rotated linked occurrence, including
  saved thickness, pitch and chamfer edits. Existing modeling code, public
  signatures and serialized IR remain unchanged. Actual catalog adoption
  remains separate.

## [Step 0145] - 2026-12-12

### Public API and behavior

- **Changed:** `Edges.from_operation(name, faces=(Faces.TOP,))` selects
  the upper rim of a named direct face-attached sketch cut on the same
  body. Both chamfer and fillet are qualified on one slot and an eight-slot
  repeated feature group. Unrelated openings and lower rims are excluded.
  Arbitrary detached Boolean cuts are not included. Existing signatures
  and serialized IR remain unchanged; no migration is required.

  ```python
  from cbpf import Box, Edges, Faces, Hole, Plane, Sketch, SlotCenterToCenter2D, feature

  board = Box(200, 120, 10)
  board = board + Hole(d=5).on(board.top)
  with Sketch("Clamp slot", plane=board.face(Faces.TOP)) as slot:
      SlotCenterToCenter2D((20, 15), (40, 15), 8)
  tool = slot.extrude(through_all=True)
  with feature("Slot"):
      cut = board - tool
  finished = cut.chamfer(
      0.5, edges=Edges.from_operation("Slot", faces=(Faces.TOP,))
  )
  pair = finished.linear_pattern([tool, finished], count=2, spacing=35)
  upper = pair.mirror(Plane.YZ, source=[tool, finished, pair])
  model = upper.mirror(Plane.XZ, source=[tool, finished, pair, upper])
  ```

  This creates eight slots with chamfered upper rims while leaving the
  central hole and lower slot rims unchanged.

## [Step 0144] - 2026-12-12

### Public API and behavior

- **Changed:** Applied feature groups may select a supported composed
  cylinder/cone cutter as one logical operation. Patterns and feature
  mirrors retain its complete ordered cut span together with selected
  modifiers. Complete cylinder join/cut groups are supported targets for
  rectangular patterns and feature mirrors. No signature or IR format
  change; accepted on DEV.

  ```python
  from cbpf import Box, Cylinder, Plane

  plate = Box(120, 100, 10)
  a = Cylinder(d=6, h=20).move(x=15, y=15)
  b = Cylinder(d=4, h=20).move(x=25, y=15)
  tool = a + b
  cut = plate - tool
  finished = cut.chamfer(0.5, edges=[(18, 15, 5)])
  model = finished.mirror(Plane.YZ, source=[tool, finished])
  ```

  The mirror repeats both bores and the chamfer of the larger bore.
  Arbitrary detached sketch-cut groups are not included.

## [Step 0143] - 2026-12-12

### Public API and behavior

- **Changed:** Applied results of `Shape.linear_pattern()`,
  `rectangular_pattern()`, `circular_pattern()`, `path_pattern()` and
  `mirror()` can be selected as an exact source of a subsequent feature
  repeat. A selected repeat refers only to the generated members. Include
  the original cut and modifier explicitly to repeat them too. Independent
  body repetitions remain excluded; existing models require no migration.
  This behavior is accepted on DEV.

  ```python
  from cbpf import Box, Hole, Plane

  plate = Box(120, 100, 10)
  hole = Hole(d=8).on(plate.top, x=20, y=15)
  cut = plate + hole
  pair = cut.linear_pattern(hole, count=2, spacing=20)
  model = pair.mirror(Plane.YZ, source=[hole, pair])
  ```

## [Step 0142] - 2026-12-12

### Public API and behavior

- **Added:** `Shape.mirror(plane, source=...)` or `mirror(plane, feature=...)`
  selects direct applied cuts and associated chamfers or fillets for reflection
  on the same body, retaining the original operations. The existing
  `mirror(plane)` still reflects and replaces the whole body. Recursive
  repeat sources and multi-command or additive groups are not included.
  Existing models require no migration. This behavior is accepted on DEV.

  ```python
  from cbpf import Box, Hole, Plane

  plate = Box(120, 100, 10)
  hole = Hole(d=8).on(plate.top, x=20, y=15)
  cut = plate + hole
  beveled = cut.chamfer(1, edges=[(24, 15, 5)])
  model = beveled.mirror(Plane.YZ, source=[hole, beveled])
  ```

## [Step 0141] - 2026-12-12

### Internal implementation

- **Changed:** Applied feature selection in the four existing `Shape` pattern
  methods uses a common receiver-history reference contract. Public arguments,
  selected operation order, serialized IR, geometry support and error behavior
  remain unchanged. No model migration is needed. This is preparation for
  feature mirroring; feature mirroring and recursive feature repetition are
  not part of this step.

## [Step 0140] - 2026-12-12

### Public API and behavior

- **Changed:** `Text2D()` in a standard-plane `Sketch` can be extruded
  independently using `Sketch.extrude(distance)`. Disconnected letter
  regions become separate closed solids, preserving letter openings and
  editable text. Height, baseline and thickness can be parameter driven.
  Existing face-attached lettering requires no migration. Independent
  lettering is a final result, not a single-body operand.

  ```python
  from cbpf import Plane, Sketch, Text2D

  with Sketch("Letters", plane=Plane.XY) as text:
      Text2D("HELLO", height=20)
  model = text.extrude(3)
  ```

  This behavior is available in the accepted development step.

## [Step 0139] - 2026-12-11

### Public API and behavior

- **Changed:** `Shape.linear_pattern()`, `rectangular_pattern()`,
  `circular_pattern()` and `path_pattern()` accept an immediate
  fillet or chamfer result as a feature source on corresponding existing
  edges. A sequence of distinct applied holes, cuts and modifiers repeats
  the selected operations together in their original order. Each grouped
  operation must produce one feature on the same body. Existing additive
  restrictions remain in effect; arbitrary histories, Boss patterns and
  multi-command groups are not supported.
- **Added:** The four pattern methods accept `suppress=None` or a list of
  initial zero-based feature positions. Use `(i, j)` pairs for rectangular
  grids and integer positions for linear, circular and path patterns.
  Circular positions follow signed angular order; path positions follow
  travel distance. The original cannot be omitted. An omitted step remains
  omitted when restored after saved count edits. Body and sheet omission
  are not supported.
- **Changed:** `Edges.from_operation(name, faces=(Faces.TOP,))` selects
  the top rim of an unsuppressed named through hole without fixed XYZ
  edge picks. An intervening feature pattern is supported when the
  original rim survives; an unrelated bore is not selected.

  ```python
  from cbpf import Box, Edges, Faces, Hole, feature

  plate = Box(100, 80, 10)
  hole = Hole(d=8).on(plate.top)
  with feature("Bore"):
      plate = plate + hole
  beveled = plate.chamfer(
      0.5, edges=Edges.from_operation("Bore", faces=(Faces.TOP,))
  )
  model = beveled.rectangular_pattern(
      [hole, beveled], count=(3, 3), spacing=20,
      alignment="center", suppress=[(0, 0)],
  )
  ```

  This makes eight beveled holes, with one corner of the grid omitted.
  Existing single-source models require no migration. The new behavior
  is in the accepted development step, not the stable package release.

### Internal implementation

- **Fixed:** Two path patterns using the same authored path sketch reuse
  its SolidCraft sketch and curve identities, avoiding a duplicate sketch
  name when repeating holes and their edge modifiers separately.

## [Step 0138] - 2026-12-11

### Public API and behavior

- **Fixed:** `SlotArcCenter2D(center, start, width, sweep=...)` retains
  its specified width when the centerline radius changes in a saved
  SolidCraft model. Parameter-driven radius and sweep require a fixed
  center and a start point on its positive X radius. Other editable
  point coordinates remain unsupported.
- **Changed:** `SlotCenterToCenter2D(p0, p1, width)`,
  `SlotCenterPoint2D(center, end, width)` and
  `SlotOverall2D(p0, p1, width)` support independently parameter-driven
  defining points, including a fixed point paired with an editable point.
  The slot can change direction while retaining its size convention and
  specified width. Points must remain distinct; overall length must exceed
  width.

  ```python
  from cbpf import Parameter, SlotCenterToCenter2D

  x = Parameter("slot_x", 20)
  y = Parameter("slot_y", 10)
  model = SlotCenterToCenter2D((0, 0), (x, y), 4).extrude(5)
  ```

  Editing either coordinate of the second endpoint in the saved SolidCraft model changes
  the direction of the 4 mm wide slot while the first cap center stays fixed.
- **Changed:** `RegularPolygon2D(...).move(x=..., y=...)` accepts
  parameter-driven center coordinates while retaining the selected
  `across_flats` or `across_corners` dimension and orientation after
  saved edits. Side count remains a fixed even integer; named contour
  references remain unsupported.

  ```python
  from cbpf import Parameter, RegularPolygon2D

  x = Parameter("center_x", 8)
  size = Parameter("flat_distance", 13)
  model = RegularPolygon2D(sides=6, across_flats=size).move(x=x).extrude(10)
  ```

  Editing the center or flat-to-flat distance preserves the hexagon's
  orientation, with a flat along positive Y.
- **Changed:** Standard drawing views inherit the selected front occurrence.
  When the isometric tangent-edge preference is omitted, it inherits the
  explicitly set front-view preference. New full title blocks include units.

### Dependencies and compatibility

- **Changed:** The qualified SolidCraft CLI moves from 0.57.0 to 0.61.0,
  supplied by Docker v0.3.14 instead of v0.3.13. Update separately managed
  runtime pins accordingly. Existing Python modeling signatures and source
  require no migration. Compatibility of saved SolidCraft models and
  drawings with older SolidCraft versions has not been established.

### Infrastructure and tooling

- **Changed:** Qualification reads the SolidCraft image, CLI version and
  expected digest from one runtime configuration in `ci.yml`. Composition
  cases identify the backend role rather than duplicate runtime pins.
  This changes repository qualification configuration, not modeling code.

### Internal implementation

- **Changed:** Remove redundant straight-slot placement and drawing source
  commands. The measured diagonal-slot sequence drops from 17 to 13 commands;
  two drawing PNG exports remain pixel-identical. This is not a claim of
  reduced total runtime.

### Documentation

- **Changed:** Update the straight-slot and regular-polygon API reference
  to describe supported parameter edits and remaining geometry limits.

## [0.1.0] - 2026-12-11

First packaged release of CBPF, based on the qualified S0137 milestone.

### Public API and behavior

- Backend-independent Python modeling API, including 2D sketches, 3D
  primitives, parameters, Boolean operations, construction planes, features,
  component assemblies, sheet metal and drawing authoring. See the qualified
  API reference and individual milestone entries for supported operations.
- SolidCraft is the qualified CAD backend. MitCAD remains experimental.
  S0136 feature patterns of fillet/chamfer results are not executable in
  SolidCraft; S0137 revolution support retains the plane and profile
  restrictions described below. This is not a claim of full production Forge parity.

### Dependencies and compatibility

- Python 3.12 or later; the product package has no mandatory Python dependencies.
  The qualified SolidCraft CLI is version 0.57.0 and is supplied separately.
- Project-owned CBPF source and documentation are licensed under MIT.
  The package includes the license notice; external backends and third-party
  material retain their own license terms.

### Infrastructure and tooling

- Installable wheel and source distribution, verified in separate clean
  Python environments before publication; release artifacts include SHA-256
  checksums.

### Documentation

- Qualified API reference, examples, specifications, verification evidence and
  complete Stable milestone history through S0137.

## [Step 0137] - 2026-12-10

### Public API and behavior

- **Changed:** `Sketch.revolve(axis=...)` now accepts `Axis.X`, `Axis.Y`
  or `Axis.Z` for a sketch placed on a translated or rotated construction
  plane. The axis passes through the sketch origin, follows the selected
  component axis and must lie in the sketch plane.

  ```python
  from cbpf import Axis, Plane, Rectangle2D, Sketch

  plane = Plane.XZ.rotate(y=-90).move(x=3, y=4, z=8)
  with Sketch("Radial", plane=plane) as profile:
      Rectangle2D(4, 10).move(x=2, y=5)
  model = profile.revolve(axis=Axis.X, name="Turned")
  ```

  This creates a turned solid around the X direction through (3, 4, 8) mm.
  No explicit `AxisLine` is needed for this example. Translation can depend
  on parameters; rotation must be fixed. Sketches defined using the older
  `offset` argument still require a matching `AxisLine`. Use `AxisLine`
  for a different coplanar axis. Sketches on body faces or reference planes,
  open chains, text, multiple profiles and patterned profiles remain
  unsupported for this operation. Existing revolution arguments are unchanged.

## [Step 0136] - 2026-12-09

### Public API and behavior

- **Changed:** The `source` argument of `Shape.linear_pattern()`,
  `Shape.rectangular_pattern()`, `Shape.circular_pattern()` and
  `Shape.path_pattern()` now accepts the result of `Shape.fillet()` or
  `Shape.chamfer()` on the body being patterned. No new argument is required.

  ```python
  from cbpf import Box

  body = Box(80, 60, 10)
  rounded = body.fillet(1)
  model = rounded.linear_pattern(source=rounded, count=2, spacing=20)
  ```

  This example asks for two instances of the 1 mm fillet (including the
  original), spaced 20 mm apart along X. CBPF accepts the Python model
  definition, but rejects it when preparing the SolidCraft model with
  `BACKEND_UNSUPPORTED_OPERATION`. No repeated fillet is created.
  The same restriction applies to chamfers and to all four pattern methods.
  Passing a fillet or chamfer result from an unrelated body is rejected even
  when the bodies have identical dimensions. Existing supported patterns
  and their arguments are unchanged.

## [Step 0135] - 2026-12-09

### Internal implementation

- Design only: review how modeling operations are combined and referenced. No software change was
  accepted.

## [Step 0134] - 2026-12-09

### Internal implementation

- Research only: investigate rounded-slot construction and selecting opening edges. No new API or
  selector was accepted.

## [Step 0133] - 2026-12-09

### Public API and behavior

- **Added:** Negate `Axis.X`, `Axis.Y` or `Axis.Z` to obtain a negative
  unit `Vector`. For example, drill 2 mm into a 10 mm plate from its top:

  ```python
  from cbpf import Axis, Box, Hole

  model = Box(60, 40, 10) + Hole(
      d=8, depth=2, direction=-Axis.Z
  ).at(0, 0, 5)
  ```

  `-Axis.Z` is equivalent to `Vector(0, 0, -1)`. The negative value is
  a Vector, not an additional Axis member. It cannot be passed to methods
  requiring an Axis rather than a Vector. Sketch pattern directions must
  still lie in the sketch plane. Existing positive directions are unchanged.

## [Step 0132] - 2026-12-09

### Infrastructure and tooling

- **Changed:** Select tests by path in the branch's `build.yml` instead of by model group. Paths are
  relative to `tests/`. Invalid, duplicate and unavailable paths, or selections containing no
  eligible tests, are rejected. A partial SolidCraft test request runs only the selected eligible
  tests; it no longer adds smoke tests implicitly. Full Ready and permanent qualification still use
  `ci.yml`. Historical snapshots keep the original group selection. Modeling API, CAD runtime and
  test assertions are unchanged.

## [Step 0131] - 2026-12-09

### Documentation

- **Changed:** Functional specifications now describe the expected product behavior and link it to
  the API, backend specification and tests. The original repository requirements are retained as
  history rather than as current product requirements. Clarify the behavior of Box and shape
  composition and how it is tested. Python signatures and CAD code are unchanged.

## [Step 0130] - 2026-12-09

### Public API and behavior

- **Changed:** `feature()` can now name a component's single directly
  created Box, and `Component.feature(name)` can select that creation
  feature in a `configure()` column. A configuration value of `True`
  suppresses the body; `False` restores it.

  ```python
  from cbpf import Assembly, Box, Component, feature

  with Assembly("Display") as model:
      with Component("Screen"):
          Box(80, 10, 50)
      with Component("FrontPlate") as front:
          with feature("PlateBox"):
              Box(80, 2, 50)
      with Component("RearPlate") as rear:
          with feature("PlateBox"):
              Box(80, 2, 50)
      front.at(y=8)
      rear.at(y=-8)

  model.configure(
      active="Front",
      columns=(front.feature("PlateBox"), rear.feature("PlateBox")),
      rows={
          "Front": (False, True),
          "Rear": (True, False),
          "Both": (False, False),
          "None": (True, True),
      },
  )
  ```

  Select the desired row in the saved SolidCraft model to show the front
  plate, rear plate, both or neither, without rerunning Python.
  Suppression removes the solid body, not the component or occurrence
  entry in the assembly tree. Linked occurrences of the same component
  definition cannot be suppressed independently. Existing cut suppression
  is unchanged.

  This describes the corrected implementation accepted on DEV; the
  original S0130 snapshot still contains the rejected pattern-based approach.

## [Step 0129] - 2026-12-08

### Documentation

- **Added:** An assembly example shows how to move a plate to four
  predefined positions by changing two parameters in the saved model.
  The existing `Component.at()`, `Parameter` and `configure()` API
  is sufficient:

  ```python
  plate.at(y=plate_y_mm, z=plate_z_mm)
  model.configure(
      active="Front",
      columns=(plate_y_mm, plate_z_mm),
      rows={
          "Front": (8, 0),
          "Rear": (-8, 0),
          "Below": (0, -55),
          "Service": (25, 0),
      },
  )
  ```

  Here `plate_y_mm` and `plate_z_mm` are editable length Parameters.
  Selecting a row changes position, not whether the plate exists. No new
  API or independent component suppression is introduced in this step.

## [Step 0128] - 2026-12-08

### Public API and behavior

- **Added:** `Plane.move(x=0, y=0, z=0)` and
  `Plane.rotate(x=0, y=0, z=0)` create reusable construction planes for
  sketches and `Shape.mirror()`. Translation is in mm, rotation in degrees.
  The rotation is around the plane origin using the component's X, Y and Z
  axes in that order. The original plane is unchanged.

  ```python
  from cbpf import Plane, Rectangle2D, Sketch

  plane = Plane.XY.move(z=20).rotate(x=30)
  with Sketch("Tilted", plane=plane) as sketch:
      Rectangle2D(12, 6)
  model = sketch.extrude(4, name="Prism")
  ```

  This creates a 12 × 6 mm profile on a plane 20 mm above XY, tilted
  30 degrees around X, then extrudes it 4 mm normal to that plane.
  Distances and angles can be parameter expressions. Face-derived planes
  and combinations with revolution, loft and path patterns have not yet
  been verified. Standard planes and existing sketch positioning still work.

## [Step 0127] - 2026-12-08

### Public API and behavior

- **Added:** `Sketch.linear_pattern(..., auto_suppress=False)` accepts
  `auto_suppress=True` to remove an entire optional row of holes when its
  editable count reaches zero. The cut is restored when the count becomes
  positive again.

  ```python
  from cbpf import Axis, Box, Circle2D, Faces, Sketch, cadmath

  length_mm = 250
  count = cadmath.max(0, cadmath.floor((length_mm - 91.7) / 100) + 1)
  plate = Box(80, length_mm, 4)
  with Sketch("Optional holes", plane=plate.face(Faces.TOP)) as sketch:
      seed = Circle2D(d=4)
      sketch.linear_pattern(
          seed, count=count, spacing=100, direction=Axis.Y,
          alignment="center", auto_suppress=True,
      )
  model = plate - sketch.extrude(through_all=True)
  ```

  At 250 mm the pattern makes two holes; at 50 mm the count is zero
  and the cut is suppressed. Increasing the saved length restores the
  cut without rerunning Python. Start with a positive count, including
  the original hole. The row must be the only geometry in its cutting
  sketch and the cut must be the final solid cut or an eligible through-cut
  before sheet-metal folding. Mixed sketches, chained patterns and explicit
  region selections are not supported. The default remains False.

## [Step 0126] - 2026-12-08

### Public API and behavior

- **Added:** `Compensation(fixed=0, relative=0, minimum=None, maximum=None)`
  calculates a dimensional correction per side: fixed mm plus the nominal
  dimension multiplied by a unitless fraction, limited by optional bounds
  in mm. All four settings are fixed numbers.
  `grow()` adds the correction and `shrink()` subtracts it.

  ```python
  from cbpf import Box, Compensation, grow, shrink

  nominal_mm = 10
  SLIDE = Compensation(relative=0.005, minimum=0.15, maximum=0.2)
  PRINT = Compensation(fixed=0.1)
  model = Box(grow(nominal_mm, SLIDE), shrink(nominal_mm, PRINT), 4)
  ```

  At the initial nominal value the box measures 10.3 × 9.8 × 4 mm.
  Both helpers default to `faces=2`; use `faces=1` for a one-sided
  adjustment. Signed corrections and parameter expressions are supported.
  The resulting dimensions must remain valid for the geometry.

- **Added:** `ComponentProperties(material=None, appearance=None,
  compensation=None)` groups reusable component settings. Declare
  `properties = ComponentProperties()` on a decorated model class.
  `with_properties()` replaces the complete set; `with_compensation()`,
  `with_material()` and `with_appearance()` replace one setting.
  Compensation changes only dimensions explicitly adjusted in the model
  code. It does not automatically offset all surfaces, set a global printer
  tolerance or propagate to child components. Existing models are unchanged.

## [Step 0125] - 2026-12-08

### Internal implementation

- **Changed:** Stabilize the S0124 implementation without changing modeling signatures, parameter
  dependencies, geometry or examples.

### Documentation

- **Changed:** Organize the API reference by modeling task and object type. Show a short explanation
  and usage example before the complete operation description. Add drawing and presentation
  summaries while retaining existing links and executable examples.

## [Step 0124] - 2026-12-08

### Internal implementation

- **Changed:** Reduce repeated SolidCraft queries when selecting edges
  created by earlier features and when identifying a feature to pattern.
  In ten measured model sequences, CAD command calls fell from 236 to 218
  (7.6% fewer). This is a command-count comparison, not a measured reduction
  in total build time. Existing modeling operations and runtime versions
  are unchanged.

## [Step 0123] - 2026-12-07

### Public API and behavior

- **Added:** `Assembly.with_exploded_view(name, *, scale=None, moves=None)`
  defines an exploded assembly view. `show_exploded(name)` selects it and
  `show_assembled()` restores the assembled presentation.

  ```python
  from cbpf import Box, Component

  with Component("Cube") as first:
      Box(10, 10, 10)
  second = first.copy(name="Second").at(x=30)
  third = first.copy(name="Third").at(x=60)
  assembly = first + second + third

  assembly.with_exploded_view("Automatic", scale=1.5)
  assembly.with_exploded_view(
      "Manual", moves=[(second, (0, 25, 0)), (third, (0, 50, 10))]
  )
  assembly.show_assembled()
  model = assembly.show_exploded("Manual")
  ```

  The manual view displaces the second and third cubes by the given world
  XYZ distances in mm. Physical assembly positions are unchanged.
  Use a positive automatic scale up to 100, or explicit fixed displacements.
  Complete the assembly before defining views. Restore the assembled view
  before interference inspection. Shared nested occurrences that cannot
  be positioned independently, rotation, animation, parameter-driven
  displacement and MitCAD are not supported.

## [Step 0122] - 2026-12-07

### Public API and behavior

- **Changed:** `Shape.flange(edges=...)` and `Shape.hem(edges=...)`
  can select an original sheet edge by its adjacent faces instead of an XYZ
  point. For example, add a 20 mm flange to the top-right edge of a blank:

  ```python
  from cbpf import Anchor, Rectangle2D, Sketch

  with Sketch("Blank") as blank:
      Rectangle2D(80, 40)
  sheet = blank.sheet_metal(thickness=2, bend_radius=2)
  model = sheet.flange(edges=Anchor.TOP + Anchor.RIGHT, height=20)
  ```

  For a named straight profile segment, use
  `Edges.from_profile("right", sides="top")` or `sides="bottom"`.
  Multiple edge pairs may be combined, but not both skins of the same rim.
  Only original straight unsplit edges are supported; newly formed flange
  edges, curved edges, ambiguous and split edges are rejected.
  Fixed XYZ picks still work. `path_flange()` still requires a fixed pick.

## [Step 0121] - 2026-12-07

### Public API and behavior

- **Fixed:** `Shape.feature_suppress_when(source, parameter, *, below)`
  accepts a fixed length constant or arithmetic expression as `parameter`
  for sheet-metal cuts. For example, with `RAIL_MM = 50`, the call
  `sheet.feature_suppress_when(tool, RAIL_MM, below=91.7)` suppresses
  the previously applied cut. A fixed length of 100 mm leaves it active.
  Fixed inputs do not create an editable CAD parameter or suppression rule.
  The threshold is in mm for a fixed length, or in the editable input's
  declared unit. Expressions depending on editable parameters are still
  unsupported as switch inputs; pass the editable Parameter itself instead.
  Fixed inputs for ordinary solid cuts remain unsupported.

## [Step 0120] - 2026-12-07

### Public API and behavior

- **Added:** `Component.attach(target, ...)` and
  `Occurrence.attach(target, ...)` can create a revolute joint between
  two sibling occurrences. Define the joint coordinate frames with
  `AnchorFrame(origin, z, x)` or named frames returned by `anchors()`.

  For two hinge leaves with a named frame "hinge_axis":

  ```python
  moving.attach(
      fixed, parent="hinge_axis", child="hinge_axis",
      kind="revolute", value=60, limits=(0, 180), name="Hinge",
  )
  model = fixed + moving
  ```

  The stationary leaf stays fixed and the moving leaf starts at 60 degrees,
  with motion limited to 0–180 degrees in SolidCraft. The joint remains
  available after saving and reopening. The defaults are `value=0`,
  `limits=None`, `flip=False` and `name="Revolute"`.
  Joint frames, initial angle and limits must be fixed. Other joint types,
  parameter-driven or topology-derived frames, joint chains, explicit
  child placements and copying attached assemblies are not supported.
  Existing geometric placement with `on()` and `align()` is unchanged.

## [Step 0119] - 2026-12-07

### Public API and behavior

- **Changed:** `feature_suppress_when(source, parameter, *, below)` accepts fixed numeric inputs for
  sheet-metal cuts and supports a separate automatic switch in each independent sheet-metal
  definition, one per definition. A fixed value selects the initial cut state without creating extra
  parameters or rules. Editable lengths still suppress the cut below the threshold and restore it at
  or above the threshold. Linked occurrences share the same switch. Combining automatic switches
  with manual configurations has not been verified.

## [Step 0118] - 2026-12-07

### Internal implementation

- **Changed:** Divide SolidCraft command execution into session, sketch, solid, assembly and
  parameter code. Remove repeated checks where tests confirm the same results. CAD object
  identification, model validation, geometry, component membership and parameter editing are
  unchanged.

## [Step 0117] - 2026-12-07

### Dependencies and compatibility

- **Changed:** `SolidCraftConnector(..., allowed_paths=())` accepts a keyword-only tuple of
  directory paths that the host allows SolidCraft to access. By default, access is limited to the
  workspace. Direct Python hosts that previously relied on implicit environment permissions must
  create and inject the configured connector. The standalone CLI still accepts those environment
  settings. Embedded and scripted connectors do not apply them automatically. The modeling API and
  geometry are unchanged.

## [Step 0116] - 2026-12-07

### Public API and behavior

- **Changed:** Use multiple independent `Sketch.linear_pattern()` rows in one through-cut on flat
  sheet metal before folding. Each count includes the original. A component can contain several
  separate sheet-metal bodies and ordinary solids without joining them automatically.
- **Changed:** `feature_suppress_when(source, parameter, below=...)` also supports a through-cut
  made in an XY sketch on flat sheet stock before folds. Declare the switch on the completed sheet,
  including a sheet in a reusable component. An initially absent cut is saved as a suppressed
  feature and restored when its length parameter is increased. One switch per CAD document is
  supported; linked occurrences share it. Pattern counts must remain positive. Multiple switches and
  zero counts are not included.

## [Step 0115] - 2026-12-07

### Public API and behavior

- **Added:** `DrawingView(tangent_edges=None)` and
  `Component.with_drawing(tangent_edges=None)` control tangent-edge
  visibility. Set True to show tangent edges or False to hide them.
  None retains the inherited setting: the drawing template setting for
  the drawing, or the drawing setting for an individual view.

### Dependencies and compatibility

- **Changed:** Upgrade from SolidCraft 0.54.1 to 0.57.0 and from runtime
  container v0.3.11 to v0.3.13.

## [Step 0114] - 2026-12-07

### Public API and behavior

- **Fixed:** `Shape.linear_pattern()` and `Shape.rectangular_pattern()`
  accept a count of one. The count includes the original, so the editable
  pattern remains in the model without creating copies.
  Counts must be integers from 1 to 500; zero is not supported.

- **Added:** `Shape.set(**changes)` and `Component.set(**changes)`
  change parameter values after model construction. Numeric values
  use declared units; expressions remain dependent on their parameters.
  The original construction values are retained. General combinations
  with configurations, targeting child components and verified rollback
  are not included.

- **Added:** `Shape.feature_suppress_when(source, parameter, *, below)`
  suppresses the final cut of an ordinary solid when an editable input
  falls below a threshold and restores it at or above the threshold.

  ```python
  from cbpf import Box, Cylinder

  size_mm = 80
  body = Box(size_mm, 20, 4)
  cutter = Cylinder(d=5, h=20)
  model = body - cutter

  model.feature_suppress_when(cutter, size_mm, below=60)
  model.set(size_mm=50)
  ```

  Build an 80 mm plate with a 5 mm hole, then set the final length to
  50 mm. The cut is suppressed in the saved model. At 60 mm or more
  it is restored without rerunning Python. Pass the original cutter
  or placed Hole; a named feature is not needed. Create the nominal
  cut active and use positive pattern counts. No later operation may
  depend on the cut.

## [Step 0113] - 2026-12-06

### Public API and behavior

- **Changed:** `Hole`, `CounterboreHole`, subtraction of a `Cylinder`, and finite sketch-extrusion
  cuts can remove material from supported sheet-metal bodies before or after forming. Sheet-metal
  rules, component membership, flat patterns and parameter editing are preserved. No new cutting API
  is required. Feature patterns of cuts remain limited to the supported through-cuts on flat stock.

## [Step 0112] - 2026-12-06

### Public API and behavior

- **Changed:** A reusable component definition can contain one sheet-metal body and its sequence of
  sheet-metal operations. Linked occurrences share the body definition and sheet-metal rule.
  Distinct rules with the same name are kept separate. Multiple raw sheet-metal bodies in one
  component and new configuration combinations are not supported yet. Public signatures are
  unchanged.

## [Step 0111] - 2026-12-06

### Infrastructure and tooling

- **Changed:** Reuse shell measurements in tests, clarify the reusable Hole test layout and improve
  checks of sketch-pattern center positions after editing a saved model. The modeling API,
  implementation and examples are unchanged.

## [Step 0110] - 2026-12-06

### Public API and behavior

- **Added:** `Forge.set_import_paths()` and `get_import_paths()` configure the ordered Python module
  directories used to load a model. Paths support `*` and `**` globs. If several directories contain
  the same module name, the first match is used. Python paths and module cache are restored after
  loading. An empty list clears the configuration. The CLI accepts repeated `--import-path` options.
  There is no automatic project discovery, package manager or embedded filesystem access.

## [Step 0109] - 2026-12-06

### Public API and behavior

- **Changed:** Cut several separate round and slotted openings through flat sheet metal with one
  sketch extrusion. Repeat that cut with `rectangular_pattern()` before `fold()`. The operations
  retain the sheet-metal body and its rule. Unlike `perforate()`, they remove material from the 3D
  geometry. General sheet-metal Boolean operations and assemblies are not introduced.

## [Step 0108] - 2026-12-06

### Public API and behavior

- **Added:** `Component.with_drawing(target=None, ...)` defines a
  technical drawing of a component occurrence. Defaults are
  `template="iso-a4-part"`, `sheet_name="Sheet 1"` and `gap_mm=20`
  (mm). Optional settings include `name`, `scale`, `views`,
  `properties`, `title_block`, `title_block_style`, `revision`,
  `notes` and `dimensions`.

  ```python
  from cbpf import Box, Component, DrawingNote, DrawingView

  with Component("SamplePlate") as model:
      Box(80, 50, 8, name="Plate")

  model.with_drawing(
      name="SamplePlate",
      scale="1:1",
      views={
          "front": DrawingView(at=(65, 110)),
          "top": DrawingView(at=(65, 165)),
          "right": DrawingView(at=(140, 110)),
          "iso": DrawingView(at=(220, 150), visual_style="shaded"),
      },
      notes=(DrawingNote("All dimensions in mm", (20, 25)),),
  )
  ```

  This declares four views and a note on a 1:1 drawing of the plate.
  View and note locations are paper coordinates in mm.
  `DrawingRevision` defines revision information.
  `DrawingDimension.linear()`, `radial()` and `faces()` define
  dimensions associated with model geometry. Use model-space coordinates
  for geometry selection and mm for paper offsets. Use `num()` when
  initial selection coordinates must be read from parameters.

- **Added:** `Forge.create_drawing()`, `create_drawings()`,
  `inspect_drawing()` and `export()` create, inspect and export
  drawings and models. Generate the geometry first and explicitly call
  drawing creation; `with_drawing()` alone does not create a sheet.
  Supported associative dimensions follow later model edits.
  STEP/STL represent the current design. In embedded use, the host
  application is responsible for export.

## [Step 0107] - 2026-12-06

### Dependencies and compatibility

- **Changed:** **Breaking change:** The Python distribution name changes
  from `forge-dev` to `cbpf`; the import and CLI names change from
  `forge` to `cbpf`.

  ```python
  # Before S0107
  from forge import Box

  # From S0107
  from cbpf import Box
  ```

  Change the installation dependency from `forge-dev` to `cbpf` and
  CLI invocations from `python -m forge` to `python -m cbpf`.
  The Forge class keeps its name. There is no compatibility alias
  for `import forge`. Earlier snapshots keep their package names;
  modeling behavior is unchanged.

## [Step 0106] - 2026-12-06

### Public API and behavior

- **Added:** `Shape.hem(edges=..., length=..., gap=None, flip=False)`
  folds selected sheet edges back through 180 degrees.
  A supplied positive gap is twice the inside bend radius; otherwise
  the sheet-metal rule supplies the radius.

- **Added:** `Shape.path_flange(edge=..., path=..., radius=None)`
  forms a flange along a completed open chain of 1–64 connected straight
  segments belonging to the sketch. Arcs are not supported.

- **Added:** `Shape.perforate(diameter=..., pitch=..., margin=None,
  pattern="staggered")` defines manufacturing perforations.

  ```python
  from forge import Rectangle2D, Sketch

  with Sketch("Blank") as blank:
      Rectangle2D(60, 40)
  sheet = blank.sheet_metal(thickness=2, bend_radius=2)
  model = sheet.perforate(diameter=5, pitch=10, margin=5, pattern="square")
  ```

  This defines 5 mm perforations on a 10 mm square grid, with a
  5 mm margin. Pitch must exceed diameter. Square and staggered
  patterns are supported. Perforations affect the flat pattern, DXF
  and reported net material volume, but do not cut physical holes in
  the 3D geometry.

## [Step 0105] - 2026-12-05

### Public API and behavior

- **Added:** `Sketch.line(start=..., end=...)` defines a fold line.
  `Shape.fold(line=..., angle=90, fixed=None, position="centerline",
  flip=False)` bends a sheet along that line or a line defined by two
  fixed points.

  ```python
  from forge import Rectangle2D, Sketch

  with Sketch("Blank") as blank:
      Rectangle2D(80, 40)
  sheet = blank.sheet_metal(thickness=2, bend_radius=2)
  with Sketch("Fold line") as sketch:
      line = sketch.line(start=(20, -20), end=(20, 20))
  model = sheet.fold(line=line, angle=90, fixed=(-30, 0, 0))
  ```

  Bend the blank by 90 degrees about the line at X=20 mm, keeping the
  side containing (-30, 0, 0) fixed. The signed angle must be nonzero
  and less than 180 degrees in magnitude. The sheet rule is retained.

- **Added:** `Shape.flange(edges=..., height=..., angle=90,
  height_from=None, position=None, flip=False)` adds a flange along
  existing sheet edges. For example, on the same flat blank use
  `sheet.flange(edges=[(40, 0, 2)], height=20)` to form a 20 mm flange
  on the right edge. Select edges with fixed XYZ points; height and
  angle must be positive. Named edge selectors, signed edge angles
  and general combinations of sheet-metal operations are not yet supported.

## [Step 0104] - 2026-12-05

### Public API and behavior

- **Added:** `Sketch.sheet_metal(*, thickness, bend_radius,
  k_factor=0.5, rule_name="Forge Sheet")` makes a sheet-metal body with
  an editable sheet-metal rule, rather than a solid extrusion.

  ```python
  from forge import Rectangle2D, Sketch

  thickness_mm = 2
  with Sketch("Blank") as blank:
      Rectangle2D(80, 40)
  model = blank.sheet_metal(
      thickness=thickness_mm, bend_radius=2, k_factor=0.44
  )
  ```

  This creates an 80 × 40 × 2 mm blank, with a default inside bend
  radius of 2 mm and K-factor 0.44. The initial operation requires one
  closed profile in a completed standalone XY sketch without translation,
  rotation or patterns. Thickness and bend radius must be positive;
  `0 < k_factor < 1`. Only one standalone sheet body is supported.

- **Added:** Define an open cross-section with `Sketch.chain(start=...)`,
  `line_to(end)`, `tangent_arc_to(end)` and `finish()`, and form
  sheet metal with `contour_flange(distance=..., thickness=...,
  bend_radius=..., k_factor=0.5, rule_name=..., flip=False, reverse=False)`.

  ```python
  from forge import Plane, Sketch

  end_height_mm = 30
  with Sketch("Contour", plane=Plane.XZ) as sketch:
      chain = sketch.chain(start=(0, 0))
      chain.line_to((35, 0))
      chain.tangent_arc_to((40, 5))
      chain.line_to((40, end_height_mm))
      contour = chain.finish()
  model = contour.contour_flange(
      distance=50, thickness=2.5, bend_radius=2.5, k_factor=0.44
  )
  ```

  This forms a 50 mm wide sheet along a rounded L-shaped cross-section.
  A tangent arc requires a preceding straight segment and a fixed
  endpoint. General bend-allowance and direction-option combinations
  have not been verified.

## [Step 0103] - 2026-12-05

### Internal implementation

- **Changed:** Consolidate code for paths, text in sketches, plastic features, hole options and
  parameter handling in components and occurrences. No change to the modeling API or supported
  geometry.

## [Step 0102] - 2026-12-05

### Internal implementation

- **Changed:** Consolidate code for parameter units, position/orientation calculations and reference
  planes. Public signatures, serialized model data, placement order, object identifiers and limits
  on editable placement are unchanged.

## [Step 0101] - 2026-12-05

### Internal implementation

- **Changed:** Reorganize the code that prepares and sends CAD commands and reads their replies.
  Public API, serialized model data, body and feature selection, generated geometry and CAD
  communication protocol are unchanged.

## [Step 0100] - 2026-12-05

### Public API and behavior

- **Added:** Decorated `@component` and `@assembly` factories expose
  `instance()`, `with_material(Material)` and `with_appearance(color)`.

  ```python
  from forge import Box, component

  @component
  class Part:
      def build(self):
          return Box(10, 6, 4)

  RedPart = Part.with_appearance("Red")
  left = RedPart.instance().at(x=-40)
  right = RedPart.instance().at(x=40)
  ```

  The two red parts share one definition and have independent positions.
  Each fresh instance starts at the origin without rotation; `copy()`
  instead uses the source occurrence's position and orientation.
  Ordinary class calls create independent definitions. Reuse requires
  matching factory, arguments, parameter references and presentation
  settings in the same containing component. Mutable/custom arguments
  and variadic instance inputs are rejected. Material and appearance
  methods return new factories without modifying or building the
  original. Different colors use different definitions. Colors accept
  opaque `#RRGGBB` or Red/Blue. An explicit `model = Part.instance(...)`
  still exposes editable parameters.

- **Changed:** Shell face selection can be used after supported patterns
  of added material, provided the selected face can still be identified.
  Ambiguous faces are rejected.

## [Step 0099] - 2026-12-05

### Internal implementation

- **Changed:** Assembly generation now prepares all component definitions, creates linked
  occurrences in dependency order and then places them. This is an internal change: component
  coordinates, copy positions and orientations, public signatures and serialized model data remain
  unchanged. No new joint or parameter-driven placement is introduced.

## [Step 0098] - 2026-12-05

### Public API and behavior

- **Changed:** `Shape.rectangular_pattern(source, ...)` can repeat
  material added by a cylinder union or an extrusion from a sketch
  attached to a face, immediately after the union.

  ```python
  from forge import Anchor, Box, Circle2D, Faces, Sketch

  plate = Box(100, 60, 2, anchor=Anchor.BOTTOM)
  with Sketch("Post", plane=plate.face(Faces.TOP)) as sketch:
      Circle2D(d=6).move(x=-20, y=-10)
      Circle2D(d=2.5).move(x=-20, y=-10)
  post = sketch.extrude(4)
  plate = plate + post
  model = plate.rectangular_pattern(post, count=(2, 2), spacing=(40, 20))
  ```

  This creates four hollow posts, each 4 mm high, on one plate.
  The original body remains a single solid; SolidCraft repeats the
  added feature instead of copying the plate. Pass the original tool
  or operation result; `feature()` is not required.
  Existing patterns of cuts, holes and revolutions still work.
  Other additive pattern modes, intervening modifiers and using a
  whole-body pattern in further modeling operations have not been
  verified. SolidCraft 0.54.1 does not support Boss patterns; Forge
  does not substitute other geometry.

## [Step 0097] - 2026-12-05

### Public API and behavior

- **Added:** `Assembly(name, *, occurrence_name=None)` and `@assembly`
  create named groups of component occurrences and nested assemblies.

  ```python
  from forge import Assembly, Box, Component

  with Assembly("Frame") as model:
      with Component("Board") as board:
          Box(60, 40, 10)
      other = board.copy(name="Second")
      other.at(x=80)
  ```

  Frame contains two occurrences of the same Board definition, 80 mm
  apart along X. Use `a + b` to group components without joining
  their solids. An unnamed sum does not add an extra assembly-tree
  node. Name a group before moving or copying it as a unit. Existing
  component placement, linked copies and automatic parameters from
  the explicit model assignment apply. Placement is joint-free;
  no general assembly solver or public Placement class is included.

## [Step 0096] - 2026-12-05

### Public API and behavior

- **Added:** `Sketch.extrude(..., taper_deg=0)` and profile `extrude(..., taper_deg=0)` support
  draft angles on a finite, one-sided rectangle or circle extrusion. The angle must be greater than
  -90° and less than 90°. Positive angles widen the extrusion; negative angles narrow it; zero gives
  straight walls. Through-all, symmetric and interval extrusions, explicitly selected regions and
  patterned tapered extrusions are excluded.
- **Added:**
  `TaperedBox(length, width, height, from_z=..., inset=..., anchor=Anchor.CENTER, name=None)` makes
  a rectangular body with a straight base and inward-sloping top walls. `from_z` is measured from
  the bottom; `inset` is the reduction per side at the top. The body is made from joined extrusions
  rather than an approximated loft.
- **Changed:** `Component.at()` and `move()`, and the corresponding Occurrence methods, accept fixed
  dimensions and parameter expressions for the first placement of an occurrence at its original
  position and orientation. Subsequent parameter-driven moves and copies have not been verified. In
  an explicit `model = ...` assignment, numeric arguments of a local or imported function or
  decorated class can become editable parameters, including imports through a module alias and calls
  with presentation settings. Ordinary helper functions and child defaults remain fixed.
- **Fixed:** Keep different body names distinct, find the remaining mirrored body after dependent
  operations, and select the current end plane of a supported Box+Loft union for a subsequent sketch
  cut. Side and oblique reference planes of lofts and arbitrary combinations are not supported.

## [Step 0095] - 2026-12-05

### Public API and behavior

- **Fixed:** A finite extrusion used as a cutting tool can contain several separate closed profiles
  in a standard-plane sketch. The tool must be unnamed, unshifted, not copied and contain no sketch
  patterns. Subtract it from the intended body. This does not add support for standalone multi-body
  extrusions, named or copied tools, or cuts that split a body. No signature change.

## [Step 0094] - 2026-12-05

### Public API and behavior

- **Added:** `Edges.between(body1_name, body2_name, faces=...)`
  selects an edge created by joining two independently created,
  named bodies.

  ```python
  from forge import Edges, Faces, Rectangle2D

  base = Rectangle2D(10, 10).move(-5, -5).extrude(20, name="Base")
  lip = Rectangle2D(6, 3).move(2, -6.5).extrude(16, name="Lip").move(z=2)
  model = (base + lip).fillet(
      0.8, edges=Edges.between("Base", "Lip", faces=(Faces.RIGHT, Faces.BACK))
  )
  ```

  This rounds the new join edge between the original right face of
  Base and the back face of Lip. The directions are in component
  coordinates and their order matches the two names, not the combined
  body's outside faces. The selector supports uninterrupted unions
  of separately created, named bodies, including tested rigid copies
  and mirrors. It does not support joins created directly by a primitive
  or face extrusion, intervening modifiers, split edges, cuts or
  intersections. Ambiguous selections raise an error.

## [Step 0093] - 2026-12-04

### Public API and behavior

- **Added:** `Material(name, *, density_g_cm3, color=None)` defines a named material for the CAD
  model, with density in g/cm³ and optional opaque color. Choose a name distinct from built-in CAD
  materials. Set default material and color on a completed component with `with_material(material)`
  and `with_appearance(color)` before copying, placing or exposing its definition. Direct
  single-body components inherit these settings unless the body has its own material or color.
  Nested component definitions keep their own settings; linked copies share the original definition.
  Separate material per occurrence and defaults for multi-body patterns are not supported.

## [Step 0092] - 2026-12-04

### Public API and behavior

- **Added:** `Sketch(..., origin=None, rotation=None)` positions and rotates a standard sketch
  plane. The XYZ origin is expressed in component coordinates and may depend on length parameters.
  Rotation uses fixed XYZ angles in degrees, applied in X-Y-Z order around that origin. The existing
  `offset` must be zero. Sketches and finite extrusions are supported. Parameter-driven rotation,
  revolution, loft and path patterns on these planes are not yet supported. Existing offset, face
  and reference-plane sketches are unchanged.

## [Step 0091] - 2026-12-04

### Internal implementation

- Investigation only: asymmetric fillets after mirroring, saving and reopening a model. No software
  change was accepted for this step.

## [Step 0090] - 2026-12-04

### Public API and behavior

- **Added:** `Shape.configure(*, active, columns, rows, drives=None)`
  and `Component.configure()` create a configuration table in a saved
  SolidCraft model.

  ```python
  from forge import Box, Parameter

  size_mm = Parameter("size_mm", 80)
  model = Box(size_mm, 20, 4)
  model.configure(
      active="Medium", columns=(size_mm,),
      rows={"Medium": (80,), "Small": (60,)},
  )
  ```

  Select Medium for an 80 mm long box or Small for 60 mm, without
  rerunning Python. Columns can contain editable parameters and named
  features; a boolean True suppresses a feature. Numeric cells use the
  declared parameter units; SolidCraft checks expression strings.
  Named `drives` provide independent parameter overrides through
  checkboxes. The selected row is applied after initial geometry creation.

- **Added:** `feature(name, *, suppressed=False)` names a cut and can
  start it suppressed. It remains in the feature history so a later
  configuration can restore it. Completed components and occurrences
  provide `feature(name)` to select named features, including supported
  nested component paths. Linked occurrences share the feature history
  and cannot be suppressed independently. Arbitrary groups of CAD
  commands and joint-drive configurations are not supported.

## [Step 0089] - 2026-12-04

### Public API and behavior

- **Changed:** Add tests for corner-radius edits and reject invalid tangent geometry. Even when the
  inner and outer radii are each positive, their sum can leave insufficient space for adjacent
  tangent regions. The reported small guide failed for this reason, not because of a Forge error.
  Forge does not clamp the radii, approximate the geometry or bypass the sketch solver. No public
  signature change.

## [Step 0088] - 2026-12-04

### Public API and behavior

- **Added:** Create plastic-part features with `Boss(d=..., h=..., hole_d=..., direction=...)`,
  `Lip(width=..., height=...)`, `Rest(width=..., height=..., length=..., along=..., direction=...)`
  and
  `SnapFit(length=..., thickness=..., width=..., catch_depth=..., catch_length=..., hook=..., direction=...)`.
  Place a feature with `at(x,y,z)` at a fixed point on the body surface and apply it with
  `body + feature`. Dimensions can depend on parameters.
- **Added:** Place a boss on the inside floor of a shell with
  `Boss.on(body.face(Faces.INNER_BOTTOM), x=0, y=0)`. X and Y are fixed coordinates in the
  component; the boss follows changes to the shell wall thickness. Other face-mounted plastic
  features and parameter-dependent placement coordinates have not been verified.

## [Step 0087] - 2026-12-04

### Public API and behavior

- **Added:** Select inner walls, outer walls and rims of shells with `Faces.INNER_*`,
  `Faces.OUTER_*` and `Faces.RIM_*` in `Shape.face()` and edge selectors such as
  `Edges.between(Faces.OUTER_BACK, Faces.RIM_TOP)`. The requested face must still exist and be
  unambiguous. If a later operation splits it into several matching faces, the selector fails
  instead of choosing the largest face. Selection after copy, mirror or rotation and from ambiguous
  starting planes has not been verified. Code iterating over `Faces` now sees additional members;
  use the six original directions explicitly when only cardinal faces are wanted.

## [Step 0086] - 2026-12-04

### Public API and behavior

- **Changed:** `Shape.rectangular_pattern(source, ...)` can repeat a previously applied unnamed
  cutting tool made by joining Cylinder and Cone shapes with relative moves. SolidCraft applies the
  cuts in order and repeats them together in one feature pattern. Dimensions, placement, count and
  pitch may depend on parameters. Individual features and whole-body patterns still work. Mixed,
  named or copied compound tools, circular or path patterns of groups, and multiple separately
  selected features have not been verified.

## [Step 0085] - 2026-12-04

### Public API and behavior

- **Changed:** Plain numeric constants imported from Python modules can be used in expressions with
  length and angle parameters without becoming editable parameters themselves. In supported
  calculations and ratios, Forge infers mm or degrees from the other operands. Imported constant
  names do not trigger unit conversion based on their suffix. Expressions with conflicting units or
  ambiguous dimensional products still raise an error. No new import helper is required.

## [Step 0084] - 2026-12-04

### Internal implementation

- **Changed:** Update consumer examples, historical test-result lookup and test organization after
  moving the package to the repository root. No public API or modeling changes. Existing suspended
  tests remain suspended.

## [Step 0083] - 2026-12-04

### Infrastructure and tooling

- **Changed:** Move the active package, API, examples and tests to the repository root. Install the
  selected source checkout from its root rather than a step directory. Historical steps remain
  available under `snapshot/stepXXXX` tags and existing commit references remain valid. Regular
  qualification no longer rebuilds every historical step.

### Dependencies and compatibility

- **Changed:** Distribution name becomes `forge-dev` instead of `forge-dev-step0082` and earlier
  step-specific names. Update installation dependencies. `from forge import ...` and the modeling
  API are unchanged.

## [Step 0082] - 2026-12-04

### Public API and behavior

- **Changed:** `Sketch(plane=body.top)` and other named reference planes on finite standard-plane
  extrusions follow the extrusion dimensions: top/bottom for XY, front/back for XZ, right/left for
  YZ. A reference to an earlier extrusion end stays at that original end after later joins or cuts
  of the same body; it does not select the current outermost face. Side reference planes also follow
  the dimensions of simple unpatterned rectangle, rounded rectangle and circle extrusions. Fixed
  rotations rotate the reference planes with the body. Supported unions with matching plane normals
  use the outermost extent of both operands. Arbitrary profile sides, parameter-dependent rotations
  and general cut/intersection extents are not supported. Use `Shape.face()` when an actual CAD face
  is needed instead of a reference plane.

### Infrastructure and tooling

- **Changed:** Temporarily suspend Tube-family CAD tests and the ellipse Shell parameter-edit test
  because of their execution time. The implementation is still present, but these cases are not
  retested in this step.

## [Step 0081] - 2026-12-04

### Infrastructure and tooling

- **Changed:** Reorganize the test suite without changing the existing modeling coverage or public
  API. The remaining older CAD tests are listed separately and still run during qualification.

## [Step 0080] - 2026-12-03

### Public API and behavior

- **Added:** `Loft(sections, *, name=None)` creates one solid
  between two completed standalone sketches.

  ```python
  from forge import Circle2D, Loft, Sketch

  with Sketch("Foot") as foot:
      Circle2D(r=8)
  with Sketch("Tip", offset=12) as tip:
      Circle2D(r=4)
  model = Loft([foot, tip], name="Frustum")
  ```

  The result is a circular frustum 12 mm high with end diameters
  16 and 8 mm. Both sketches must belong to the same component,
  each contain one closed region and lie on parallel standard
  planes at distinct signed normal offsets. Section order is
  preserved and offsets may depend on parameters. An unnamed,
  untransformed loft can be joined to or subtracted from a body
  with `+` or `-`. Additional sections, guide rails, open
  contours and arbitrary section planes are not supported.

## [Step 0079] - 2026-12-03

### Public API and behavior

- **Added:** `Sketch.revolve(*, axis, angle=360, sym=False, name=None)`
  revolves one closed profile from a completed standalone sketch
  around an axis in its plane.

  ```python
  from forge import Axis, Plane, Rectangle2D, Sketch

  with Sketch("Radial", plane=Plane.XZ) as profile:
      Rectangle2D(10, 4).move(x=5, y=2)
  model = profile.revolve(axis=Axis.X, name="Turned")
  ```

  This makes a 10 mm long cylinder of 8 mm diameter along X.
  The sweep must be positive and no greater than 360 degrees.
  `sym=True` splits the total sweep equally to either side.

- **Added:** `Sketch(..., offset=0)` places a standard plane at a
  signed distance along its normal; the distance may depend on
  parameters. To revolve a shifted sketch, specify a matching
  `AxisLine(direction, origin=...)` with a fixed Axis/Vector
  direction. An unnamed, untransformed revolved solid can be
  joined or subtracted using `+` or `-` and used directly
  as a feature-pattern source. Other transformed or attached
  revolution tools are not included.

## [Step 0078] - 2026-12-03

### Public API and behavior

- **Added:** Placed holes can be copied, moved, positioned and rotated
  with `copy()`, `move()`, `at()` and `rotate()`. Combine holes
  using `+` to form an ordered group.

  ```python
  from forge import Box, Hole, Vector

  seat = Hole(d=6, direction=Vector(0, 0, -1)).at(0, 0, 0) + Hole(
      d=6, direction=Vector(0, 0, -1)
  ).at(10, 0, 0)
  model = Box(60, 40, 10, name="Plate") + (
      seat.copy().at(0, -5, 5).rotate(z=90).move(x=5)
  )
  ```

  This defines a reusable pair of 6 mm holes 10 mm apart,
  then rotates the pair by 90 degrees about its first entry
  and places it on the plate. The resulting hole centers are
  (5, -5) and (5, 5) mm. Adding the group to a Shape creates
  the individual drilling features. Rotation uses fixed axis-angle
  or XYZ degrees; both rotation and composition require explicit
  drilling directions. Holes attached directly to faces cannot
  be copied, transformed or grouped. The group is not a pattern
  source. Parameter-dependent hole dimensions remain editable.

## [Step 0077] - 2026-12-03

### Public API and behavior

- **Added:** Create hollow profiles with open axial ends.
  `Tube(d=..., wall=..., h=..., axis=Axis.Z, anchor=Anchor.CENTER)` makes a round tube of constant
  radial wall thickness. `RectTube(width, depth, wall, h, *, anchor=Anchor.CENTER)` makes a
  rectangular tube. `OvalTube(width, depth, wall, h, *, anchor=Anchor.CENTER)` makes an elliptical
  tube with constant inward wall thickness; width must exceed depth and the wall must be thinner
  than the minimum radius of curvature. Use Tube for equal diameters. Dimensions may depend on
  parameters and the selected anchor stays fixed. See S0082 for the later suspension of tube tests.

## [Step 0076] - 2026-12-03

### Public API and behavior

- **Added:** `Polygon2D.copy()` and `Path2D.copy()` create independent contours, including names,
  circular arcs, corner radii and parameter expressions. Each copy is a separate entity in an open
  sketch. A closed sketch or a different sketch cannot be modified. `mirror(Axis.X)` reflects Y
  coordinates; `mirror(Axis.Y)` reflects X coordinates. Inside a sketch, the method changes only the
  selected contour; outside a sketch, it returns a new contour. Copy first if the original must
  remain. Unlike `Sketch.mirror()`, this does not add a mirror constraint between the contours.

## [Step 0075] - 2026-12-03

### Public API and behavior

- **Changed:** `Edges.between()` can select an edge between a named
  fillet/chamfer face and the side face of an original named profile
  segment.

  ```python
  from forge import Edges, Polygon2D

  body = Polygon2D([
      ("a", (0, 0)), ("b", (60, 0)),
      ("c", (60, 40)), ("d", (0, 40)),
  ]).extrude(15)
  body = body.chamfer(2, edges=Edges.between("a", "b"), name="bevel")
  model = body.chamfer(0.5, edges=Edges.between("bevel", "a"))
  ```

  This adds a second bevel at the edge shared by the first bevel and
  the remaining side of profile segment a. Both names must refer to
  the same body. Missing, duplicate or nonadjacent names raise an error.
  Selection between two original profile segments still works.

### Infrastructure and tooling

- **Changed:** Move complete comparisons against production CAD models
  to the extended test suite; keep small feature regression tests in
  the primary suite. MitCAD runtime tests are removed from regular
  qualification. Continued MitCAD compatibility is not verified by
  these tests.

## [Step 0074] - 2026-12-03

### Public API and behavior

- **Added:** `SlotCenterPoint2D`, `SlotCenterToCenter2D` and `SlotOverall2D` support moving a
  diagonal slot of fixed local shape with parameter-dependent X/Y offsets. Defining both diagonal
  endpoints with independent parameter expressions is still unsupported.
- **Fixed:** `Sketch.mirror(source, axis)` returns only the mirrored curves, not the original.
  Mirroring the result a second time therefore no longer duplicates the original curves. Linear,
  rectangular and circular pattern results still include the original. A chained operation refers to
  the curves that existed when it was created, not to additional instances generated by later count
  changes.

## [Step 0073] - 2026-12-03

### Public API and behavior

- **Changed:** `Sketch.extrude(through_all=True)` supports top and bottom reference planes derived
  from a box in the same component, in addition to explicit `Face` references. Centered planes can
  use the matching CAD face; supported moved planes keep their own coordinate origin and a height
  that follows the box dimensions. Subtract the extrusion from the body it refers to. Arbitrarily
  rotated components and side reference planes are not included.

## [Step 0072] - 2026-12-03

### Public API and behavior

- **Added:** `Shape.shell(thickness, *, open=Faces.TOP)` hollows a solid with constant inward wall
  thickness and removes the selected faces. Pass one `Faces` value or a list/tuple of distinct
  directions, each matching one planar face. Thickness must be positive, in mm. Duplicate or
  impossible openings and invalid thickness are rejected. Outward shells and sealed cavities are not
  supported.

## [Step 0071] - 2026-12-03

### Public API and behavior

- **Added:** `Text2D(text, *, height=6, font="DejaVu Sans Bold")` defines text in a sketch on a face
  for engraving or raised lettering of finite depth or height. Text must be one nonblank line of
  printable ASCII. Height is the capital-letter height in mm; `move()` offsets the baseline. Closed
  spaces inside characters such as O remain holes. Extruding standalone text into multiple separate
  bodies is not yet supported.

## [Step 0070] - 2026-12-03

### Public API and behavior

- **Changed:** `Hole.on()` supports drilling and countersinking on the top or bottom of bodies
  extruded from independent `Plane.XY` sketches, with either positive or negative extrusion
  distances. The hole drills inward from the selected face, regardless of extrusion sign. On the
  bottom face of an unshifted XY extrusion, use `y=-world_y` to reach the corresponding world
  coordinate. Other extrusion planes and general rotated reference planes have not been verified.

## [Step 0069] - 2026-12-03

### Public API and behavior

- **Added:** `Shape.with_material(name, *, density_g_cm3, color=None)` assigns a named material in
  the CAD model with fixed density and optional opaque RGB hex color. `Shape.with_appearance(color)`
  sets the body's display color without changing its material or mass. An explicit appearance
  overrides the material's color. Matching material definitions are reused; conflicting definitions
  with the same name are rejected. Independent body copies inherit these settings. Apply material
  and color after geometry is complete. MitCAD does not support these assignments.

## [Step 0068] - 2026-12-03

### Public API and behavior

- **Added:** `Shape.fillet(..., name=None)` and
  `Shape.chamfer(..., name=None)` can name the feature separately from
  the body. `Edges.from_operation(name, faces=...)` selects edges
  created by the named feature.

  ```python
  from forge import Box, Edges, Faces, FRONT, RIGHT

  body = Box(60, 40, 24).chamfer(
      4, edges=FRONT + RIGHT, name="outer_corner"
  )
  model = body.chamfer(
      0.5, edges=Edges.from_operation("outer_corner", faces=(Faces.TOP,))
  )
  ```

  First bevel the front-right vertical corner by 4 mm, then add a
  0.5 mm bevel to the edge where the first bevel meets the top face.
  Selection fails if required faces are missing. Renamed or split
  faces, copy/join sequences and arbitrary generated faces have
  not been verified.

## [Step 0067] - 2026-12-03

### Public API and behavior

- **Added:** `Shape.fillet(..., tangent_chain=False)` and `Shape.chamfer(..., tangent_chain=False)`
  accept a keyword-only option to extend the operation along tangentially connected edges. Set
  `True` to include those edges in SolidCraft. The default still processes only the selected edges.
  MitCAD rejects `True`; asymmetric chamfer flip restrictions are unchanged.

## [Step 0066] - 2026-12-03

### Public API and behavior

- **Changed:** **Breaking change:** Standard sketch planes now use
  the following coordinate directions:

  | Plane | Local X | Local Y | Positive extrusion |
  | --- | --- | --- | --- |
  | XY | +X | +Y | +Z |
  | XZ | +X | +Z | -Y |
  | YZ | +Y | +Z | +X |

  Previously XZ used -Z as its vertical sketch direction and extruded
  toward +Y for a positive distance. To keep an existing XZ model in
  the same world coordinates, reverse its affected local Y coordinates
  and signed extrusion distances. For example, an XZ rectangle previously
  moved to local Y=10 mm and extruded by +8 mm must now be moved to
  Y=-10 mm and extruded by -8 mm. Symmetric extrusions are unaffected by
  the sign change of the normal. `Up` now points along +Z in XZ.
  Sketches on faces or named reference planes and solid mirror planes
  are unchanged.

## [Step 0065] - 2026-12-03

### Public API and behavior

- **Added:** `Edges.at_start("segment")` and `Edges.at_end("segment")`
  select the extrusion edge at the start or end of a named profile segment.
  Use `+` to combine selectors in one fillet or chamfer.

  ```python
  from forge import Edges, Polygon2D

  body = Polygon2D([
      ("a", (0, 0)), ("b", (60, 0)),
      ("c", (60, 40)), ("d", (0, 40)),
  ]).extrude(15)
  model = body.fillet(
      2, edges=Edges.at_start("a") + Edges.at_end("b")
  )
  ```

  This rounds the two opposite vertical corners at (0, 0) and (60, 40)
  with a 2 mm radius. `Edges.between("a", "b")` selects the vertical edge
  at their common vertex, in either argument order.
  An edge selected twice is processed only once. Fixed XYZ pick lists
  cannot be combined with these selectors. Invalid names or edges
  removed by earlier features raise an error.

## [Step 0064] - 2026-12-03

### Public API and behavior

- **Fixed:** Fillets and chamfers can find edges after earlier rounds, bevels and cuts when
  SolidCraft has assigned numbered or compound face names. This fixes the tested Wall Hook sequence
  of fillets, chamfers and holes. The selector syntax and defaults are unchanged. Ambiguous face
  adjacency and general selection among stepped or coplanar faces are still unsupported.

## [Step 0063] - 2026-12-03

### Public API and behavior

- **Added:** Use Python `Enum` and `IntEnum` members in `@component` class fields, defaults,
  constructor inputs and overrides to choose a model variant when creating a component. The original
  enumeration member is passed to the Python code, which builds only the selected branch. This does
  not create an editable enumeration in the CAD parameter table or a feature suppression switch.
  Numeric parameter handling is unchanged.

## [Step 0062] - 2026-12-03

### Public API and behavior

- **Changed:** `Shape.on(target, x=..., y=...)` can place a Box or Cylinder aligned with the
  component axes on the highest planar top face of a joined body in the same component. Dimensions
  and offsets remain dependent on parameters. `Hole.on(body.top)` also selects the highest
  outward-facing planar top face. The selection fails if two faces share the greatest height or if
  no suitable face exists. `body.face(Faces.TOP)` still requires exactly one face with the specified
  normal, regardless of height. Other orientations and relative placement combinations are not
  added.

## [Step 0061] - 2026-12-03

### Infrastructure and tooling

- **Changed:** The list of supported operation combinations is based on executed tests and recorded
  CAD runtime versions rather than manually declared results. No modeling API change; the tests do
  not cover every possible combination.

## [Step 0060] - 2026-12-03

### Dependencies and compatibility

- **Changed:** Upgrade from SolidCraft 0.53.0 to 0.54.1 and from runtime container v0.3.10 to
  v0.3.11. The modeling API is unchanged. Opening and editing a saved 0.53 model with a modeled
  standard thread has been verified; arbitrary custom threads have not.

## [Step 0059] - 2026-12-03

### Internal implementation

- **Changed:** Tests reuse one prepared CAD runtime container per runtime type rather than preparing
  one for each test. Each CLI process still runs separately with its own working environment. CAD
  sessions are not shared and tests do not run CAD commands in parallel. Product API and runtime
  versions are unchanged.

## [Step 0058] - 2026-12-03

### Public API and behavior

- **Added:** `Shape.linear_pattern(source=None, *, count=..., spacing=...,
  ...)` and the rectangular, circular and path variants can repeat a
  previously applied Hole or cut without naming it with `feature()`.

  ```python
  from forge import Box, Cylinder

  plate = Box(200, 80, 10)
  cutter = Cylinder(d=8, h=20).move(x=-60)
  plate = plate - cutter
  model = plate.linear_pattern(cutter, count=4, spacing=30)
  ```

  This produces four 8 mm holes in one plate, at X=-60, -30, 0 and
  30 mm. Keep the original cutting tool in a variable and pass it
  to the pattern after applying the cut. For a through-all sketch cut,
  retain and pass the extrusion tool in the same way.
  Omitting `source` instead copies the whole body. The earlier
  `feature=` argument still works but cannot be combined with `source`.
  Repeating arbitrary modifiers, cuts on copied bodies, multiple separately
  selected features and suppressing individual instances have not been verified.

## [Step 0057] - 2026-12-03

### Dependencies and compatibility

- **Added:** Experimental support for MitCAD 0.79.0. The tested model consists of an unshifted
  bottom-anchored Box, a fixed-radius vertical fillet and a centered through-hole on TOP. Fixed
  dimensions in mm and edits in the saved model are supported. MitCAD uses its own commands and CAD
  document handling. Screenshots and other geometry are not supported in this step. The SolidCraft
  API is unchanged; the two CAD systems do not yet support the same operations.

## [Step 0056] - 2026-12-03

### Public API and behavior

- **Changed:** **Breaking change:** Replace `Depth.THROUGH_ALL` with
  `through_all=True` in hole constructors. The Depth enum is no longer
  exported.

  ```python
  # Before S0056
  Hole(d=6, depth=Depth.THROUGH_ALL)

  # From S0056
  Hole(d=6, through_all=True)
  # Or simply:
  Hole(d=6)
  ```

  A blind hole requires a positive `depth`; `through_all=False`
  requires a depth, and `through_all=True` cannot be combined with one.

- **Added:** `Hole.at(x,y,z)` can omit `direction`. For example:

  ```python
  from forge import Box, Hole

  model = Box(60, 40, 10) + Hole(d=6, depth=3).at(0, 0, 5)
  ```

  This drills 3 mm into the plate from the top face, along negative Z.
  The entry must be inside one planar face, not on an ambiguous edge
  or corner. This initial surface check is not repeated when the saved
  CAD parameters are edited.

- **Added:** `Edges.between("a", "b")` selects the extrusion edge at the
  common vertex of two named profile segments. Both names must match;
  a missing or ambiguous edge raises an error.

- **Fixed:** Embedded command replies with null feature diagnostics no
  longer lose successful results. Actual errors are still reported.

## [Step 0055] - 2026-12-02

### Public API and behavior

- **Changed:** `Shape.on(target, x=..., y=...)` can place a box on the top or bottom of another box
  in the same component, with parameter-dependent dimensions and face-local offsets. Editing these
  dimensions in SolidCraft keeps both boxes and their relative placement. Other reference-based
  placement still requires numeric coordinates; this does not add general parameter-driven
  `attach()` or `align()` support.

## [Step 0054] - 2026-12-02

### Internal implementation

- **Changed:** Share code for tracking CAD bodies and selecting planar faces between the CAD
  adapters. The Forge API, connectors and modeling behavior are unchanged. This does not add general
  reference-frame support or new MitCAD capabilities.

## [Step 0053] - 2026-12-02

### Internal implementation

- Reorganized the Python modeling code and its intermediate representation
  by operations, components and primitives. Public imports, origin
  conventions and serialized model data were intended to remain unchanged.
  The original PR passed qualification, but the post-merge qualification
  workflow failed. No new modeling capability is claimed.

## [Step 0052] - 2026-12-02

### Public API and behavior

- **Changed:** **Breaking change:** Apply `Hole`, `CounterboreHole`,
  `CountersinkHole` and `ThreadedHole` with `body + hole`, not
  `body - hole`.

  ```python
  from forge import Box, Hole, Vector

  plate = Box(60, 40, 10)
  hole = Hole(d=6, direction=Vector(0, 0, -1)).at(0, 0, 5)
  model = plate + hole
  ```

  The result is a 60 × 40 × 10 mm plate with a 6 mm through-hole,
  drilled from the top. The plus operator adds a drilling feature,
  which removes material. `plate - hole` is now rejected.
  Subtracting a solid cutting tool with `-` is unchanged.

- **Added:** Hole constructors accept `d=` or `r=` and corresponding
  radius/diameter alternatives for recesses. These dimensions can depend
  on parameters. Through-all holes and placement on a face of the body
  being drilled still work. Face placement through supported feature
  sequences keeps its coordinate system; more general rotated or
  Boolean-result reference frames, stepped/multiple faces and hole
  groups are not yet supported.

## [Step 0051] - 2026-12-02

### Documentation

- **Added:** A flat M8 mounting-rail example uses `SlotOverall2D`, three sketch patterns, a fixed
  pitch and one editable overall length. This example does not model folded sheet metal or introduce
  a new API.

## [Step 0050] - 2026-12-02

### Public API and behavior

- **Added:** Create curved slots with
  `SlotArcCenter2D(center, start, width, *, end=None, sweep=None)`. The center and start define the
  centerline radius. Supply either an end direction or a positive counterclockwise sweep in degrees,
  not both. Parameter-driven radius and sweep have been verified with a fixed center and start along
  positive X. `SlotArcThreePoint2D(start, through, end, width)` uses three fixed centerline points
  and supports major and clockwise arcs; width may depend on a parameter. Width is the full diameter
  of the semicircular ends. Both produce closed profiles for extrusion and cutting.

## [Step 0049] - 2026-12-02

### Public API and behavior

- **Changed:** **Breaking change:** Only direct public numeric assignments
  automatically create named input parameters. Assigning an expression
  or an existing Parameter no longer adds a derived parameter or alias
  to the SolidCraft parameter table.

  ```python
  from forge import Box, Parameter

  size_mm = 50
  radius_mm = size_mm / 2
  model = Box(size_mm, radius_mm, 10)
  ```

  Only `size_mm` appears in the parameter table. The box width still
  follows `size_mm / 2`. To publish the calculated width as a named
  dependent parameter, replace the assignment with
  `radius_mm = Parameter("radius_mm", size_mm / 2)`.
  Both parameters will then appear in the table; the width remains
  dependent on the input.

## [Step 0048] - 2026-12-02

### Public API and behavior

- **Added:** Create straight slots with semicircular ends. `SlotCenterPoint2D(center, end, width)`
  uses the slot midpoint and one end-circle center; `SlotCenterToCenter2D(p0, p1, width)` uses both
  end-circle centers; `SlotOverall2D(p0, p1, width)` uses the two outer endpoints along the slot
  axis, whose distance must exceed the width. Width is the full diameter of each semicircle, in mm.
  Fixed points may define any direction; parameter-dependent endpoints must share a horizontal or
  vertical axis. Editing the parameters in SolidCraft keeps the selected length convention.

## [Step 0047] - 2026-12-02

### Public API and behavior

- **Added:** Uppercase numeric assignments at module level, such as `PITCH_MM = 100`, can carry
  length or angle units without becoming editable CAD parameters. These constants can be used in
  function and class model definitions. Uppercase values without a recognized unit suffix remain
  ordinary Python numbers. The automatic conversion does not apply to local or class assignments, or
  to uppercase expressions that are not numeric literals.

## [Step 0046] - 2026-12-02

### Public API and behavior

- **Added:** `Cone(d=... | r=..., h=..., top_d=... | top_r=..., ...)` creates a cone or frustum.
  Omit both top dimensions, or specify zero, for a pointed cone. Base size and height must be
  positive. Parameter changes that turn a point into a flat top have not been verified.
  `Torus(major=..., minor=..., anchor=Anchor.CENTER, name=None)` creates a ring torus about Z, with
  `0 < minor < major`. Both shapes keep their selected bounding-box anchor when dimensions change.
  Placement relative to another shape's reference planes is not yet supported.
- **Added:** Specify `d=` or `r=` for Circle2D and Cylinder. Sphere accepts `r=` or `d=` in addition
  to its existing positional radius or `radius=`. Do not supply both alternatives.
  Parameter-dependent radii and diameters remain editable.

## [Step 0045] - 2026-12-02

### Public API and behavior

- **Fixed:** Box, Cylinder and Sphere keep their selected `anchor` at the intended position when
  editable dimensions change. Using `at(..., anchor=...)` with a different anchor, followed by
  `move()` or `rotate()`, keeps placement dependent on the dimensions instead of freezing the
  initial coordinates. No signature change. Relative `attach()`, `on()` and `align()` still require
  numeric reference positions. Unsupported geometry or placement produces a diagnostic.

## [Step 0044] - 2026-12-02

### Public API and behavior

- **Added:** `RoundedRectangle2D(length, width, *, radius)` creates a
  centered rounded rectangle. The radius must be positive and less than
  half the shorter side. `Ellipse2D(length, width)` uses local X/Y
  diameters; edits that swap the major/minor axes or make them equal
  have not been verified. `RegularPolygon2D(sides=..., across_flats=... |
  across_corners=...)` requires exactly one size and a fixed even side
  count from 4 to 200; parameter-driven center movement has not been
  verified. All three profiles can be used in sketches and extrusions;
  named contour references are not provided.

- **Removed:** **Breaking change:** Replace the old methods on named
  profiles with properties:

  ```python
  # Before S0044
  profile.segment_names()
  profile.vertex_names()

  # From S0044
  profile.segments.names
  profile.vertices.names
  ```

## [Step 0043] - 2026-12-02

### Public API and behavior

- **Added:** Drill a body using `Hole(d=..., depth=Depth.THROUGH_ALL, direction=None)`. Supply a
  positive depth for a blind hole. `CounterboreHole` adds `counterbore_d` and `counterbore_depth`;
  `CountersinkHole` adds `countersink_d` and `countersink_angle=90`;
  `ThreadedHole(thread="M6", ...)` creates a tapped hole, with a cosmetic thread unless modeled. Use
  `hole.at(x,y,z)` with an explicit inward direction and an entry point on the body surface, or
  `hole.on(target, x=0, y=0)` with face-local coordinates that follow changes to the body. Apply
  with `body - hole` in this step (changed in S0052). Hole operations are not standalone solid
  cutters. Missing or ambiguous faces and references to a different shape fail.

## [Step 0042] - 2026-12-02

### Public API and behavior

- **Changed:** **Breaking change:** Linear, rectangular and circular sketch,
  body and feature patterns replace `alignment="left"` and `"right"`
  with `"start"` and `"end"`. `"center"` is unchanged. The default
  changes from `"right"` to `"start"`. Replace `"right"` with `"start"`
  and `"left"` with `"end"` to retain the corresponding placement.

  For a linear pattern along positive X with the original at X=0,
  `count=4` and `spacing=10` mm:

  | alignment | X coordinates in mm |
  | --- | --- |
  | `"start"` | 0, 10, 20, 30 |
  | `"center"` | -10, 0, 10, 20 |
  | `"end"` | -30, -20, -10, 0 |

  The original stays at X=0 and is included in the count.
  `reversed=True` reverses placement, including the side with the
  extra copy for even centered counts. Rectangular patterns accept
  pairs of alignment values, one for each direction. Path patterns
  have no alignment argument. General feature mirrors and groups of
  multiple features are not supported.

## [Step 0041] - 2026-12-02

### Public API and behavior

- **Added:** `body.vertices` and `body.segments` provide read-only
  access to named vertices and segments. Use `.names` for the
  ordered names or `["name"]` for one reference. Planar profiles
  provide the same collections.
  `Edges.from_vertices()` selects extrusion edges at named vertices.

  ```python
  from forge import Edges, Polygon2D

  body = Polygon2D([
      ("a", (0, 0)), ("b", (60, 0)),
      ("c", (60, 40)), ("d", (0, 40)),
  ]).extrude(15)
  vertex = body.vertices["b"]
  model = body.fillet(2, edges=Edges.from_vertices(vertex))
  ```

  This rounds the vertical edge at (60, 0) with a 2 mm radius.
  `Edges.from_profile("a", sides="both")` instead selects the
  horizontal edges generated by profile segment a at both ends
  of the extrusion. Pass names or reference objects. Selection
  after rigid transformations, renaming and supported cuts of a
  single-contour extrusion has been tested. Missing or ambiguous
  edges fail; arbitrary changes to body topology are not supported.

## [Step 0040] - 2026-12-02

### Dependencies and compatibility

- **Changed:** Upgrade from SolidCraft 0.50.0 to 0.53.0 using runtime container v0.3.10. Modeling
  and application APIs are unchanged. The standalone connection handles server notifications
  separately from command replies. Keep original 0.50.0 files if they must still open in that
  version: files saved by 0.53 use design format 76 and require 0.53 or newer. `chamfer(flip=True)`
  is still unsupported; operation inside a plugin host is tested separately.

## [Step 0039] - 2026-12-02

### Public API and behavior

- **Added:** Run CAD commands inside a host application with
  `SolidCraftBackend(connector=EmbeddedConnector(host_run))`. The synchronous callback accepts a
  command name and JSON arguments and returns JSON. It does not start a subprocess or perform an MCP
  handshake. Opening or closing Forge does not create, reset or close the host's CAD document.
  Saving files and screenshots through this connector are not supported; the host handles saving,
  permissions and rollback. Full plugin-host operation has not been verified.

## [Step 0038] - 2026-12-02

### Public API and behavior

- **Changed:** **Breaking change:** `Forge.load_model(source, *, filename=None)`
  now reads Python source text or bytes instead of a file path.

  ```python
  # Before S0038
  ir = forge.load_model("plate.py")

  # From S0038
  ir = forge.load_file_model("plate.py")
  # Or supply Python source directly:
  ir = forge.load_model("from forge import Box\nmodel = Box(60, 40, 10)")
  ```

  `filename` labels diagnostics (default `<model>`); it does not open a
  file. There is no automatic path detection or compatibility alias.
  Both loading methods compile the same Python model definition.

## [Step 0037] - 2026-12-02

### Public API and behavior

- **Added:** `Shape.chamfer(distance, *, distance2=None, flip=False, edges=Edges.VERTICAL)` bevels
  selected edges. Supply a second positive setback for an asymmetric chamfer. Both distances may be
  parameter expressions. Edge selection works as with fillet. SolidCraft 0.50.0 rejects `flip=True`;
  reversed bevel orientation has not been tested successfully. Tangent edges are not included
  automatically.

## [Step 0036] - 2026-12-02

### Public API and behavior

- **Added:** `Shape.fillet(radius, *, edges=Edges.VERTICAL)` rounds selected edges. Radius is a
  positive dimension in mm and may be a parameter expression. Select vertical, horizontal, parallel
  or all edges, intersections of two named faces or the boundary of a face using `Edges` and the
  directions `TOP`, `BOTTOM`, `LEFT`, `RIGHT`, `FRONT`, `BACK`. Fixed XYZ points on edges are also
  accepted. A curved edge is selected as horizontal only if it lies on the required plane. Tangent
  edges are not included automatically.

## [Step 0035] - 2026-12-02

### Public API and behavior

- **Added:** Name one cut with `feature(name)` to obtain a `Feature` reference; define the cutting
  tool before entering the context. Pass `feature=...` to `Shape.linear_pattern()`,
  `rectangular_pattern()`, `circular_pattern()` or `path_pattern()` to repeat that cut. Without this
  argument, the pattern creates separate bodies that cannot be used in further modeling operations.
  Counts include the original. `path_pattern(path=..., count=..., spacing=..., feature=None)`
  follows one unrounded closed Polygon2D or Path2D contour in a completed standard-plane sketch; the
  copies keep their orientation. Individual instance suppression and feature configuration are not
  supported.

## [Step 0034] - 2026-12-02

### Public API and behavior

- **Added:** `Sketch.extrude(..., profiles=[(x,y), ...])` extrudes
  the closed regions containing the specified points in sketch
  coordinates.

  ```python
  from forge import Circle2D, Rectangle2D, Sketch

  hole_mm = 8
  with Sketch("Plate") as sketch:
      Rectangle2D(60, 40)
      Circle2D(d=hole_mm)
  model = sketch.extrude(10, profiles=[(-20, 0)])
  ```

  The result is a 60 × 40 × 10 mm plate with an 8 mm hole.
  Selecting `profiles=[(0, 0)]` instead gives the circular disk.
  Selecting both points gives a full rectangle without a hole.
  The points select regions; they are not selection radii.

- **Added:** For a rectangular pattern of one circle, `select(indices)`
  and `exclude(indices)` return a SketchProfileSelection that can
  be supplied as `profiles=...`. Indices are zero-based and select
  the original grid positions without changing the sketch curves.
  New positions created by later count changes are not selected
  automatically. Deleting selected curves can invalidate the extrusion.
  Circular and mixed-pattern selection is not supported.

## [Step 0033] - 2026-12-01

### Public API and behavior

- **Added:** `Sketch.linear_pattern(source, count=..., spacing=...)`
  makes a row; defaults are `direction=Axis.X`, `alignment="right"`
  and `reversed=False`. `Sketch.rectangular_pattern(source,
  count=(nx, ny), spacing=...)` makes a grid with optional
  `alignment`, `reversed` and `suppress=None`.

  ```python
  from forge import Box, Circle2D, Faces, Sketch, cadmath

  width_cm = 70
  margin_mm = 40
  pitch_mm = 76
  ny_count = 7
  nx_count = cadmath.floor((width_cm - 2 * margin_mm) / pitch_mm) + 1
  hole_mm = 20

  plate = Box(width_cm, 540, 15)
  with Sketch("Hole grid", plane=plate.face(Faces.TOP)) as sketch:
      seed = Circle2D(d=hole_mm)
      sketch.rectangular_pattern(
          seed, count=(nx_count, ny_count),
          spacing=pitch_mm, alignment="center",
      )
  model = plate - sketch.extrude(through_all=True)
  ```

  Initially the plate has a 9 × 7 grid of 20 mm holes on a 76 mm
  pitch. The X count follows changes to the width, with a nominal
  40 mm margin used in the count calculation. Counts include the
  original and can depend on parameters. Grid spacing can be one
  pitch or an X/Y pair. Alignment and reversal take a single value
  or an X/Y pair, not separate second-axis arguments.

- **Added:** `Sketch.circular_pattern(source, count=..., center=None,
  angle=360, ...)` uses a fixed center in sketch coordinates
  (the origin by default). A full turn divides the angle by count;
  a partial turn divides by count minus one.
  `Sketch.mirror(source, axis)` creates copies constrained about
  the local X or Y axis.

- **Added:** A rectangular pattern of one circle supports
  `suppress=[(i,j), ...]` to turn selected generated positions into
  construction geometry. Indices are zero-based. The original cannot
  be suppressed, and a suppressed grid cannot be chained into another
  pattern. Suppression is lost if an edit deletes and recreates
  the affected circles.

## [Step 0032] - 2026-12-01

### Public API and behavior

- **Added:** With `model = Plate(...)` and a locally defined `@component` class, public numeric
  class fields and constructor arguments used by geometry become editable parameters. Defaults in
  child components stay fixed; passed parameters keep their dependencies. Use
  `Parameter("left__depth_mm", 40)` for a separately named child dimension. Linked copies share the
  definition's parameters; separate parameter names must be unique across the model. Automatic
  include, alias and wildcard selection and class models that return only a body are not yet
  supported.

## [Step 0031] - 2026-12-01

### Public API and behavior

- **Added:** With `model = local_function(...)` at module level,
  numeric arguments and defaults used by geometry become editable
  parameters. A supplied Parameter is reused rather than duplicated.
  Ordinary helpers, bare calls, imported or decorated functions and
  functions with variadic arguments do not use this automatic parameter
  selection.

- **Changed:** **Breaking change:** Replace `pv()` with `num()`.
  For example:

  ```python
  # Before S0031
  from forge import pv
  _width = pv(width_mm)

  # From S0031
  from forge import num
  _width = num(width_mm)
  ```

  Both read the current numeric value in mm or degrees, not an expression
  that updates when the parameter changes. There is no `pv` alias.
  Assigning the result to a public variable can create a separate editable
  parameter; use an underscore-prefixed or uppercase variable for a fixed
  Python value.

## [Step 0030] - 2026-12-01

### Public API and behavior

- **Changed:** Use parameter expressions for sketch dimensions, polygon/path coordinates and corner
  radii, scalar extrusion distances and supported translations and rotations. The parameter table
  keeps the declared units; calculations and `pv()` use mm and degrees. Expressions for extrusion
  start/end intervals, anchors and origin-dependent placement after a parameter-driven move are not
  yet supported.
- **Added:** `cadmath.min`, `max`, `sqrt`, `abs`, `round`, `floor` and `atan` keep calculations
  dependent on the input parameters. `sqrt`, `round` and `floor` require unitless input; `atan`
  returns degrees. Unlike Python's `round`, `cadmath.round` rounds halfway values away from zero.

## [Step 0029] - 2026-12-01

### Public API and behavior

- **Added:** `Parameter(name, value, *, unit=None)` and direct public numeric assignments at module
  level define editable model parameters. Only values used by geometry appear in the CAD parameter
  table. Names beginning with an underscore and uppercase constants are not added automatically. Use
  `pv()` to read the current numeric value, or `half()` and `midpoint()` to keep calculations
  dependent on the original parameters. Centered Box, Cylinder and Sphere support length parameters
  in mm and unitless scale factors. Other anchors, sketches, transformations, unit conversions and
  component-local parameters are not yet supported. Editing a saved CAD parameter does not rerun
  Python.

## [Step 0028] - 2026-12-01

### Public API and behavior

- **Added:** `Path2D(elements)` defines a closed contour using `Start`, `LineTo`, `LineBy`, `Left`,
  `Right`, `Up`, `Down`, `ArcTo`, `ArcBy` and `Close`. `ArcTo(through=..., end=..., name=None)`
  defines an arc through three points in absolute sketch coordinates; `ArcBy` uses relative
  coordinates. Named segments and corner radii work as with Polygon2D. Open paths and center- or
  tangent-defined arcs are not supported in this step.

## [Step 0027] - 2026-12-01

### Public API and behavior

- **Added:** Round individual `Polygon2D` corners with `(x, y, radius)` or `(name, (x, y, radius))`.
  Each radius defines a tangent arc between the two adjoining straight edges. Corner and edge names
  are kept. Existing XY points remain valid. A radius that cannot fit is rejected rather than
  reduced automatically.

## [Step 0026] - 2026-12-01

### Public API and behavior

- **Added:** `Polygon2D(points)` creates a closed polygon from ordered XY points. Use
  `(name, (x, y))` for a named point and its outgoing edge; named and unnamed points may be mixed.
  The last point connects back to the first automatically. `segment_names()` and `vertex_names()`
  return the names in contour order without a CAD connection.

## [Step 0025] - 2026-12-01

### Public API and behavior

- **Changed:** `Sketch(plane=...)` accepts a standard Plane,
  a named reference plane on a shape or a Face. Coordinates
  follow the selected plane.

- **Added:** `Sketch.extrude(through_all=True)` defines a cut
  through the entire thickness of the body to which the face belongs.

  ```python
  from forge import Box, Circle2D, Faces, Sketch

  plate = Box(60, 40, 10)
  with Sketch(plane=plate.face(Faces.TOP)) as sketch:
      Circle2D(d=8).move(x=10, y=5)

  model = plate - sketch.extrude(through_all=True)
  ```

  This cuts an 8 mm hole through the plate at X=10, Y=5 mm.
  Subtract the extrusion from the body that supplied the face.
  Do not specify `distance` or `dir` with `through_all=True`.
  It does not create an infinite standalone solid.
  Finite extrusions are unchanged.

## [Step 0024] - 2026-12-01

### Public API and behavior

- **Added:** `Shape.face(Faces.TOP)` selects a planar face whose outward normal matches the
  specified direction in component coordinates. It returns a `Face` reference to that particular
  shape, not a bounding-box plane or a CAD face index. The selection fails if there is no matching
  face or more than one match. Using the face as a sketch plane becomes available in S0025.

## [Step 0023] - 2026-12-01

### Public API and behavior

- **Changed:** **Breaking change:** `Shape.rotate()`, `Component.rotate()`
  and `Occurrence.rotate()` now use the same syntax. Replace positional
  XYZ angles in component and occurrence calls with keyword arguments:

  ```python
  # Before S0023
  part.rotate(0, 0, 45)

  # From S0023
  part.rotate(z=45)
  # Alternatively: part.rotate(Axis.Z, 45)
  ```

  Angles are in degrees. The axis-angle form can also use
  `axis=Axis.Z, angle=45`. Do not mix axis-angle with XYZ arguments.
  Shape rotation returns a new shape; component and occurrence rotation
  changes the existing occurrence's placement.

## [Step 0022] - 2026-12-01

### Public API and behavior

- **Added:** `Shape.rotate(Axis.Z, 45)` or `Shape.rotate(x=..., y=..., z=...)` rotates geometry in
  degrees around the shape's own origin. XYZ rotations use the containing component's axes in X-Y-Z
  order. The pivot, body name and body identifier remain unchanged; zero angles leave the shape
  unchanged. Arbitrary axes and custom pivots are not supported. Component placement is unaffected.

## [Step 0021] - 2026-12-01

### Public API and behavior

- **Added:** `Shape.copy(*, name=None)` makes an independent copy of a final body; the original is
  kept when working inside a model or component. `Shape.rename(name)` returns a shape with the same
  geometry and a new name. Assign the returned shape before using it in further operations.
  Primitive constructors and extrusions accept `name=...`; `Shape.name` returns the supplied name or
  `None`, rather than the automatically assigned CAD identifier. Unlike component copies, body
  copies do not share a definition.

## [Step 0020] - 2026-12-01

### Public API and behavior

- **Added:** `Shape.mirror(plane)` reflects a body across `Plane.XY`, `Plane.XZ` or `Plane.YZ`
  through the local coordinate origin of the containing component. The mirrored body replaces the
  original in the final model, while the CAD feature history is kept. Component and occurrence
  placement is not mirrored.

## [Step 0019] - 2026-12-01

### Public API and behavior

- **Added:** Components can contain other component occurrences.
  `Component(name, occurrence_name=...)`, `@component(name=...)`, factory `name=...` and
  `copy(name=...)` distinguish definition names from occurrence names. `Component.child(name)` and
  `Occurrence.child(name)` return read-only child references. A missing or ambiguous name raises an
  error. No joint solver or locking is provided.

## [Step 0018] - 2026-12-01

### Public API and behavior

- **Added:** Position components and occurrences with relative `move(x=..., y=..., z=...)`, relative
  `rotate(x=..., y=..., z=...)` in degrees, or absolute `at(x=0, y=0, z=0, *, rotation=None)`.
  Supply an XYZ rotation tuple to set the orientation, or omit it to keep the current orientation.
  These methods change the existing occurrence, not the shared component definition. Copies inherit
  the position and orientation at the time of copying and can then be moved independently.

## [Step 0017] - 2026-12-01

### Public API and behavior

- **Added:** `Component.copy()` and `Occurrence.copy()` create linked copies of the same component
  definition without rebuilding its geometry. Copies start at the source position and orientation.
  Only untransformed occurrences are supported in this step.

## [Step 0016] - 2026-12-01

### Public API and behavior

- **Added:** Use `@component` on a class with a `build()` method to define a reusable component.
  Each call to the decorated class creates a new component; defining the class alone creates no
  geometry. Existing `with Component(...)` blocks still work.

## [Step 0015] - 2026-12-01

### Public API and behavior

- **Added:** `with Component(name):` groups separate solid bodies in a named component. The first
  occurrence is at the origin, without rotation. Bodies are not joined automatically. Copies,
  placement, grounding and nested components are not yet supported.

## [Step 0014] - 2026-12-01

### Public API and behavior

- **Added:** `Forge.configure_logging(path, level="INFO")` enables session logs before model
  loading. `session_directory` gives the log directory. CLI: `--log-dir` and `--log-level`. Logs
  separate readable messages from SolidCraft command traffic. Close Forge or leave its context to
  finish logging. No change to geometry or output generation.

## [Step 0013] - 2026-12-01

### Public API and behavior

- **Changed:** A model script no longer needs a `model` assignment to create independent bodies.
  Each final shape becomes a separate solid; shapes are not joined automatically. Existing scripts
  with an explicit `model` assignment still work.

## [Step 0012] - 2026-12-01

### Public API and behavior

- **Added:** `Sketch.extrude(distance, *, dir=None)` and the
  corresponding profile method create a solid from a planar profile.

  ```python
  from forge import Circle2D, Sketch

  with Sketch(name="Tube") as sketch:
      Circle2D(d=10)
      Circle2D(d=8)
  model = sketch.extrude(40)
  ```

  The result is a 40 mm long tube with 10 mm outside diameter,
  8 mm inside diameter and 1 mm wall thickness.
  A positive distance follows the sketch normal; a negative distance
  reverses it. `dir=Direction.BOTH` divides the total thickness
  equally on either side of the sketch. A tuple specifies signed
  start and end distances spanning zero. Independent profiles use XY;
  a Sketch uses its selected plane. SolidCraft supports simple
  closed regions and strictly nested rectangle/circle pairs,
  not arbitrary region selection.

## [Step 0011] - 2026-11-30

### Public API and behavior

- **Added:** `Sketch(name="Sketch", plane=Plane.XY)` collects 2D geometry in sketch coordinates.
  Geometry can be changed inside the `with` block, but not after it closes. `Rectangle2D`,
  `Circle2D(d=...)`, 2D `move()` and planar Boolean operators define profiles. No solid or implicit
  Boolean union is created. Independent planar Boolean expressions can be inspected but cannot be
  generated in CAD until S0012.

## [Step 0010] - 2026-11-30

### Public API and behavior

- **Added:** `Shape.on(target, *, x=0, y=0)` places the bottom of
  a shape against a named reference plane, with offsets in that plane
  in mm. For example, `pin.on(plate.top, x=10, y=5)` places the pin
  on the top of a plate with those face-local offsets. Join the parts
  separately using `+`. The child rotates to match the target plane.
  Origin and center targets are not supported.

- **Added:** `Shape.align(target, child)` translates the body along
  its reference plane normal until the selected planes coincide.
  The planes must already be parallel or antiparallel. No rotation
  or Boolean union is performed by `align()`. Neither method requires
  the target to have been created in CAD. References to Boolean results
  and non-cardinal references are not supported.

## [Step 0009] - 2026-11-30

### Public API and behavior

- **Added:** `Shape.attach(target, child)` positions two named
  primitive references at the same point, with opposing normals
  and aligned local X axes.

  ```python
  from forge import Box, Cylinder

  box = Box(60, 40, 10)
  cyl = Cylinder(d=8, h=20)
  model = box + cyl.attach(box.right, cyl.bottom)
  ```

  This positions the bottom of the cylinder against the right side
  of the box and points the cylinder along positive X. The plus
  operator joins the solids; `attach()` alone does not.
  Available references are `origin`, `center`, `top`, `bottom`,
  `left`, `right`, `front` and `back`. Cylinder end references
  follow its original axis, rather than its bounding box.
  The original shapes are unchanged. Persistent CAD constraints,
  offsets and references to Boolean results are not supported.

## [Step 0008] - 2026-11-30

### Public API and behavior

- **Added:** Set a primitive's local origin with `anchor=Anchor.BOTTOM`
  or another bounding-box anchor. `Shape.at(x=0, y=0, z=0, *, anchor=None)`
  places the origin at absolute coordinates in mm, replacing its previous
  position. In contrast, `move()` adds a relative displacement.

  ```python
  from forge import Anchor, Box

  model = Box(60, 40, 10, anchor=Anchor.BOTTOM).move(z=5).at(z=20)
  ```

  The final box has its bottom at Z=20 mm and its top at Z=30 mm,
  not at Z=25 and 35 mm. An explicit `anchor` in `at()` places a
  different point on the primitive's bounding box without changing
  its local origin. A Boolean result inherits the left-hand shape's
  origin; `move()` and `at()` translate the entire result.
  Explicit anchors for Boolean results are not supported.

## [Step 0007] - 2026-11-30

### Public API and behavior

- **Added:** `Cylinder(*, d, h, axis=Axis.Z)` and `Sphere(radius)` create solids centered at the
  origin. All dimensions must be finite and positive, in mm. Set the cylinder direction with
  `Axis.X`, `Axis.Y`, `Axis.Z`, the strings `X`, `Y`, `Z` or a nonzero `Vector(x, y, z)`. Vector
  length does not affect cylinder height. Sphere has no axis argument. Origin selection with
  primitive anchors is not yet available.

## [Step 0006] - 2026-11-30

### Public API and behavior

- **Added:** `a - b` subtracts the right-hand shape from the left-hand shape; `a & b` creates their
  intersection. SolidCraft supports ordered, nested Boolean operations, including compound cutting
  tools. Operations leaving one solid have been tested; general results with multiple bodies have
  not.

## [Step 0005] - 2026-11-30

### Public API and behavior

- **Changed:** SolidCraft can generate connected unions of primitives and translate them using the
  existing Box, `move()` and `+`/`|` syntax. A connected union produces one body.
- **Added:** `--backend solidcraft --connector-fixture path` uses recorded command exchanges instead
  of connecting to SolidCraft. This mode does not produce CAD geometry or measurements.

## [Step 0004] - 2026-11-30

### Public API and behavior

- **Added:** `Shape.move(x=0, y=0, z=0)` translates a shape by relative distances in mm. Both
  `a + b` and `a | b` define a Boolean union. Box is centered on all three axes. The resulting model
  definition can be inspected, but neither backend can generate moved or joined bodies until S0005.

## [Step 0003] - 2026-11-30

### Public API and behavior

- **Added:** Test model execution without a CAD system using `StubBackend()` with
  `Forge.configure_backend()` or `--backend stub`. The stub accepts one Box and returns simulated
  body names and execution IDs. Read `backend.trace` after the session closes; a new session resets
  IDs and trace. The stub cannot measure geometry, save CAD files or produce screenshots. SolidCraft
  and loading without a CAD connection remain available.

## [Step 0002] - 2026-11-30

### Public API and behavior

- **Added:** Generate a box in SolidCraft with `Forge.configure_backend(SolidCraftBackend())`.
  Configure the backend before entering the Forge context, which opens and closes the CAD session.
  Call `execute(ir)` to create the box and, as needed, `measure()`, `save(path)` or
  `screenshot(path, view=..., width=..., height=...)`. CLI: `--backend solidcraft`, optionally
  `--save path`. Loading without a CAD connection is still possible. Only a single box can be
  generated.

## [Step 0001] - 2026-11-30

### Public API and behavior

- **Added:** `Box(60, 40, 10)` defines a 60 × 40 × 10 mm box centered at the XYZ origin.
  `Forge().load_model(path)` reads a trusted Python model file and returns `ModelIR` without opening
  a CAD session. Return a Shape directly from the script; no public `Model` wrapper is needed. Use
  `python -m forge path/to/model.py` to inspect the model definition. Only Box is supported in this
  step.

## [Step 0000] - 2026-11-30

### Infrastructure and tooling

- Created the repository and shared development tools. No CAD functionality or test results are
  recorded for this step.
