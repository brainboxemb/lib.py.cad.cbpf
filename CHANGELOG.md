# Changelog

Notable changes to CAD-Bridge Python Forge (CBPF), newest first.
Step identifiers are development checkpoints, not Python package release
versions. Dates identify the original integration or recorded closure of
each checkpoint, not a later archive migration or stable MAIN promotion.
Research, design and parked checkpoints do not claim new supported
functionality. Some early entries are historical summaries; a complete
signature-level compatibility audit of those steps is not available.

## [Unreleased]

### Documentation

- **Added:** Consumer-oriented changelog and formal step-opening guidance.

## [Step 0137] - 2026-12-10

### Public API and behavior

- **Changed:** `Sketch.revolve()` with `axis=Axis.X`, `axis=Axis.Y` or `axis=Axis.Z` uses the sketch origin and the specified owner-coordinate direction on positioned or fixed-rotation construction planes. No signature change. Parameter-dependent translations are supported; editable rotations and attached/support-face sketches are not. Standard-plane offset sketches still require a matching `AxisLine`; explicit eccentric or oblique coplanar `AxisLine` values remain supported.

## [Step 0136] - 2026-12-09

### Public API and behavior

- **Changed:** `Shape.linear_pattern()`, `rectangular_pattern()`, `circular_pattern()` and `path_pattern()` accept the original applied fillet or chamfer result as a source in the Python model definition. SolidCraft still rejects repetition of these modifiers; this is not support for executing fillet/chamfer patterns. Existing single-source selection, cut suppression and signatures remain unchanged.

## [Step 0135] - 2026-12-09

### Internal implementation

- Design checkpoint only: reviewed operation composition and feature-reference design. No qualified software change.

## [Step 0134] - 2026-12-09

### Internal implementation

- Research checkpoint only: investigated rounded-slot construction and opening-edge selection. No qualified new API or selector.

## [Step 0133] - 2026-12-09

### Public API and behavior

- **Added:** Unary minus on `Axis.X`, `Axis.Y` and `Axis.Z` returns the corresponding negative unit `Vector`. Use `-Axis.Z` where a direction vector is accepted. Positive axes and operations requiring a principal `Axis` are unchanged.

## [Step 0132] - 2026-12-09

### Infrastructure and tooling

- **Changed:** Simplified automated test selection; no public modeling API change.

## [Step 0131] - 2026-12-09

### Documentation

- **Changed:** Clarified modeling fundamentals, Box and shape-composition behavior, and the relationship between specifications and verification.

## [Step 0130] - 2026-12-09

### Public API and behavior

- **Added:** `Component.configure()` accepts a named direct `Box` creation feature as a suppression column. A `True` cell suppresses that component's physical body and `False` restores it. Supports independent components with one Box each; linked occurrences of the same definition cannot be suppressed independently. Component occurrence identity is retained. No new method or argument.

## [Step 0129] - 2026-12-08

### Documentation

- **Added:** Assembly configuration examples use existing `Component.configure()`, `Parameter` and `at()` to switch a plate between four positions in a saved model without rebuilding Python. No new API or execution behavior.

## [Step 0128] - 2026-12-08

### Public API and behavior

- **Added:** `Plane.move()` and `Plane.rotate()` create reusable construction planes for sketches and `Shape.mirror()`. Translations and rotations retain scalar dependencies; standard plane behavior is unchanged. Face-derived planes and unqualified revolve, loft and path-pattern combinations are not included.

## [Step 0127] - 2026-12-08

### Public API and behavior

- **Added:** Optional `auto_suppress=True` on `Sketch.linear_pattern()` suppresses the exclusive dependent cut when an editable count reaches zero and restores it when the count becomes positive. Initial count must be positive. Supports the documented final ordinary cut and eligible pre-fold sheet cut with one exclusive row. Default behavior is unchanged.

## [Step 0126] - 2026-12-08

### Public API and behavior

- **Added:** `Compensation(fixed=..., relative=..., minimum=..., maximum=...)`, `grow()` and `shrink()` calculate per-side dimensional corrections. `grow(10, 0.1)` returns 10.2 mm and `shrink(10, 0.1)` returns 9.8 mm with the default `faces=2`; use `faces=1` for one side.
- **Added:** `ComponentProperties`, `with_properties()` and `with_compensation()` allow reusable component profiles. Declare `properties = ComponentProperties()` on a decorated model class to opt in. Compensation only affects dimensions explicitly adjusted by the model; it does not automatically offset geometry or propagate to children. Existing model definitions remain supported.

## [Step 0125] - 2026-12-08

### Internal implementation

- **Changed:** Stabilized the library; no new modeling capability claimed for this checkpoint.

### Documentation

- **Changed:** Improved API reference readability and release-readiness guidance.

## [Step 0124] - 2026-12-08

### Internal implementation

- **Changed:** Reduced repeated SolidCraft topology inspection during model execution; no new public modeling operation.

## [Step 0123] - 2026-12-07

### Public API and behavior

- **Added:** `Assembly.with_exploded_view(name, *, scale=None, moves=None)`, `show_exploded(name)` and `show_assembled()` define and select exploded presentations. Automatic scaling and fixed world-coordinate translations are supported without changing the physical assembly. Restore assembled presentation before interference inspection. MitCAD, rotation/animation and symbolic exploded moves are not supported.

## [Step 0122] - 2026-12-07

### Public API and behavior

- **Changed:** `Shape.flange()` and `Shape.hem()` accept `Anchor`/`Edges` selectors for cardinal skin/rim pairs and unions. `Edges.from_profile("right", sides="top")` selects the named original profile segment on one sheet surface; `sides="bottom"` selects the other. Only surviving straight, unsplit original base edges are supported; newly formed flange boundaries and ambiguous or split edges are rejected.

## [Step 0121] - 2026-12-07

### Public API and behavior

- **Fixed:** `feature_suppress_when()` accepts parameter-free dimensioned constants and arithmetic expressions as fixed drivers, in addition to numeric literals and editable `Parameter` inputs. Derived expressions depending on editable parameters remain unsupported; no artificial parameters are created.

## [Step 0120] - 2026-12-07

### Public API and behavior

- **Added:** `AnchorFrame(origin, z, x)` and `Component.attach()`/`Occurrence.attach()` with `kind="revolute"`, `parent`, `child`, `value`, `limits` and `name` define a hinge between named or supported explicit frames. Saved SolidCraft assemblies retain the moving relationship, including linked component occurrences. Other joint kinds and arbitrary nested joint chains are not included.

## [Step 0119] - 2026-12-07

### Public API and behavior

- **Changed:** `feature_suppress_when()` supports independent automatic sheet switches and fixed numeric drivers; length changes can restore a suppressed cut in the supported saved model.

## [Step 0118] - 2026-12-07

### Internal implementation

- **Changed:** Simplified SolidCraft execution ownership and removed backend workarounds.

## [Step 0117] - 2026-12-07

### Dependencies and compatibility

- **Changed:** Separated host filesystem path permissions from SolidCraft execution. Consumers embedding the library must retain the appropriate host path authorization; no new modeling syntax.

## [Step 0116] - 2026-12-07

### Public API and behavior

- **Changed:** Existing `Sketch.linear_pattern()` supports independent rows in a single full-depth cut on flat sheet before folding; counts include the original. Multiple independent sheet bodies and ordinary solids can coexist in one component without implicit fusion.
- **Changed:** `feature_suppress_when()` supports an initially absent pre-fold cut restored by an editable length. Zero-count patterns and multiple independent automatic switches are not included.

## [Step 0115] - 2026-12-07

### Public API and behavior

- **Changed:** Qualified drawing tangent-edge behavior with the updated runtime.

### Dependencies and compatibility

- **Changed:** Qualified SolidCraft 0.57.0 in place of 0.54.1; the reference runtime container changes from v0.3.11 to v0.3.13.

## [Step 0114] - 2026-12-07

### Public API and behavior

- **Fixed:** `Shape.linear_pattern()` and `Shape.rectangular_pattern()` accept a count of one, including the original. The editable pattern remains present even when it adds no copies. Counts must be integers from 1 to 500; zero is not supported.
- **Added:** `model.set()` supports the initial public parameter-editing workflow on an existing SolidCraft model.

## [Step 0113] - 2026-12-06

### Public API and behavior

- **Changed:** Ordinary physical cuts and holes can be applied in supported sheet-metal histories.

## [Step 0112] - 2026-12-06

### Public API and behavior

- **Changed:** Sheet-metal bodies can be owned by reusable components and their occurrences.

## [Step 0111] - 2026-12-06

### Infrastructure and tooling

- **Changed:** Improved test ownership and verification tooling; no intended modeling API change.

## [Step 0110] - 2026-12-06

### Public API and behavior

- **Added:** `Forge.set_import_paths()` and `get_import_paths()` configure ordered Python module directories for host model loading. Supports `*` and `**` globs, restores Python paths and module cache after loading, and resolves duplicate names using the first matching directory. An empty list clears the configuration. The CLI accepts repeated `--import-path`. No implicit discovery or embedded filesystem access.

## [Step 0109] - 2026-12-06

### Public API and behavior

- **Changed:** Physical cuts and rectangular feature patterns can be applied to flat sheet stock before folding.

## [Step 0108] - 2026-12-06

### Public API and behavior

- **Added:** `Component.with_drawing()` declares a drawing with named views, notes, dimensions, sheet settings and revision information. `Forge.export()` provides unified model and drawing export.

## [Step 0107] - 2026-12-06

### Dependencies and compatibility

- **Changed:** **Breaking change:** the Python distribution, import namespace and CLI change from `forge` to `cbpf`. Update installation dependencies, `from forge import ...` statements and CLI invocations to the corresponding `cbpf` forms.

## [Step 0106] - 2026-12-06

### Public API and behavior

- **Added:** `Shape.hem()`, `Shape.path_flange()` and `Shape.perforate()` extend sheet-metal construction. `path_flange()` accepts a completed open sketch chain of 1–64 connected straight segments; arcs are not supported.

## [Step 0105] - 2026-12-05

### Public API and behavior

- **Added:** `Shape.fold()` and `Shape.flange()` add bends and edge flanges to sheet material. The initial flange supports fixed XYZ edge picks and positive bend angles.

## [Step 0104] - 2026-12-05

### Public API and behavior

- **Added:** `Sketch.sheet_metal(thickness=..., bend_radius=..., k_factor=...)` creates a sheet blank from a closed XY profile. `Sketch.chain()` with `line_to()`, `tangent_arc_to()` and `finish()` defines an open contour for `contour_flange(distance=..., thickness=..., bend_radius=...)`. Initially supports one standalone sheet root.

## [Step 0103] - 2026-12-05

### Internal implementation

- **Changed:** Consolidated implementation ownership for remaining modeling families and components.

## [Step 0102] - 2026-12-05

### Internal implementation

- **Changed:** Consolidated geometry and parameter implementation ownership.

## [Step 0101] - 2026-12-05

### Internal implementation

- **Changed:** Consolidated backend operation execution and response handling.

## [Step 0100] - 2026-12-05

### Public API and behavior

- **Added:** Decorated component factories expose `instance()`, `with_material()` and `with_appearance()`. Compatible instances share one definition while each occurrence starts at identity; `copy()` instead inherits the source pose. Ordinary factory calls remain independent. Presentation variants are immutable.

## [Step 0099] - 2026-12-05

### Internal implementation

- **Changed:** Plan assembly execution across the document rather than treating each component in isolation.

## [Step 0098] - 2026-12-05

### Public API and behavior

- **Changed:** Applied operations retain identifiable results that can be used as supported feature-pattern sources, including additive features. Not arbitrary operation repetition.

## [Step 0097] - 2026-12-05

### Public API and behavior

- **Added:** Static `Assembly` composition with `+`, nested subassemblies and associative positioning.

## [Step 0096] - 2026-12-05

### Public API and behavior

- **Changed:** Added `TaperedBox(length, width, height, from_z=..., inset=...)` to create a straight rectangular base with an inward drafted top. Extended component/occurrence `at()` and `move()`, extrusion, cardinal references and explicit component-root parameter binding for the qualified consumer cases.

## [Step 0095] - 2026-12-05

### Public API and behavior

- **Fixed:** Support a detached sketch with multiple closed profiles used for the qualified cut composition.

## [Step 0094] - 2026-12-05

### Public API and behavior

- **Added:** `Edges.between("Base", "Lip", faces=(Faces.RIGHT, Faces.BACK))` selects a new join edge using the original named receiver and tool. The ordered face directions refer to the two operands. Only uninterrupted joins of independently realized operands are supported; ambiguous, missing or split edges are rejected.

## [Step 0093] - 2026-12-05

### Public API and behavior

- **Added:** Reusable component material and appearance defaults through `Material`, `with_material()` and `with_appearance()`.

## [Step 0092] - 2026-12-05

### Public API and behavior

- **Added:** `Sketch` accepts explicit positioned and rotated frames; the sketch geometry uses the authored frame.

## [Step 0091] - 2026-12-04

### Internal implementation

- Parked investigation: asymmetric edge mirror/fillet round-trip. No accepted step or qualified new behavior.

## [Step 0090] - 2026-12-04

### Public API and behavior

- **Added:** `configure()` defines named parameter/feature-state rows and independent parameter drives, including feature suppression in a saved model.

## [Step 0089] - 2026-12-04

### Public API and behavior

- **Fixed:** Accept valid corner-radius edits and reject geometrically invalid tangent constructions rather than silently accepting them.

## [Step 0088] - 2026-12-04

### Public API and behavior

- **Added:** `Boss`, `Lip`, `Rest` and `SnapFit` plastic modeling features.

## [Step 0087] - 2026-12-04

### Public API and behavior

- **Added:** Select shell faces with `Faces.INNER_*`, `Faces.OUTER_*` and `Faces.RIM_*`, for example `Edges.between(Faces.OUTER_BACK, Faces.RIM_TOP)` on an open shell.

## [Step 0086] - 2026-12-04

### Public API and behavior

- **Changed:** `Shape.rectangular_pattern()` supports repetition of the qualified composed cutting operations.

## [Step 0085] - 2026-12-04

### Public API and behavior

- **Changed:** Ordinary imported fixed dimension constants can be used in modeling expressions without creating editable parameters.

## [Step 0084] - 2026-12-04

### Internal implementation

- **Changed:** Reconciled consumer examples and test/implementation ownership.

### Documentation

- **Changed:** Updated modeling documentation.

## [Step 0083] - 2026-12-04

### Infrastructure and tooling

- **Changed:** Move to one active source package at the repository root and immutable step snapshots. Consumers pin historical snapshots rather than separate active step directories.

## [Step 0082] - 2026-12-04

### Public API and behavior

- **Changed:** Cardinal datum references for supported joins and cuts follow the current receiver geometry when dimensions change.

## [Step 0081] - 2026-12-04

### Infrastructure and tooling

- **Changed:** Organized tests by responsibility; no public modeling API change.

## [Step 0080] - 2026-12-03

### Public API and behavior

- **Added:** `Loft([foot, tip], name=None)` joins two ordered closed sketch sections, retaining supported sketch offset dependencies. Arbitrary frame/rail and general multi-section support are not claimed.

## [Step 0079] - 2026-12-03

### Public API and behavior

- **Added:** `Sketch.revolve()` creates a solid from a closed sketch profile about a supported coplanar axis; offset dependencies are retained in the qualified cases.

## [Step 0078] - 2026-12-03

### Public API and behavior

- **Changed:** Compose placed `Hole(...).at(...)` operations with `+` and reuse them through `copy()`, `at()`, `move()` and `rotate()`. Composition and rotation require explicit drilling directions; exact face-attached holes cannot be copied, transformed or composed. Rotation angles must be fixed; hole dimensions remain editable.

## [Step 0077] - 2026-12-03

### Public API and behavior

- **Added:** `Tube`, `RectTube` and `OvalTube` create hollow profiles from exact primitives and Shell.

## [Step 0076] - 2026-12-03

### Public API and behavior

- **Added:** Independent `copy()` and `mirror()` operations on supported closed planar contours.

## [Step 0075] - 2026-12-03

### Public API and behavior

- **Fixed:** `Edges.between()` preserves exact named face provenance rather than guessing an edge from a nearby coordinate.

## [Step 0074] - 2026-12-03

### Public API and behavior

- **Changed:** Support parameter-dependent translation of the qualified fixed diagonal slot geometry.

## [Step 0073] - 2026-12-03

### Public API and behavior

- **Changed:** `Sketch.extrude()` supports through-all cuts from same-owner cardinal datum references.

## [Step 0072] - 2026-12-03

### Public API and behavior

- **Added:** `Shape.shell()` creates a hollow solid with inward wall thickness on supported geometry.

## [Step 0071] - 2026-12-03

### Public API and behavior

- **Added:** `Text2D` supports editable text in attached sketches.

## [Step 0070] - 2026-12-03

### Public API and behavior

- **Changed:** `Hole.on()` supports face-relative drilling on independent positive and negative XY extrusions in the qualified cases.

## [Step 0069] - 2026-12-03

### Public API and behavior

- **Added:** `Shape.with_material()` and `Shape.with_appearance()` assign material and appearance to the final body.

## [Step 0068] - 2026-12-03

### Public API and behavior

- **Added:** `Shape.fillet()` and `chamfer()` accept an operation `name`. `Edges.from_operation(name, faces=...)` selects supported generated cap boundaries without renaming the body.

## [Step 0067] - 2026-12-03

### Public API and behavior

- **Added:** Optional `tangent_chain=True` on `Shape.fillet()` and `chamfer()` includes tangent continuations of selected edges. Exact-edge selection remains the default.

## [Step 0066] - 2026-12-03

### Public API and behavior

- **Changed:** `Plane.XY` maps local X/Y to world +X/+Y, `Plane.XZ` to +X/+Z and `Plane.YZ` to +Y/+Z. Normals are +Z, -Y and +X respectively. Review existing sketches, especially positive XZ extrusions, if they relied on the previous orientation.

## [Step 0065] - 2026-12-03

### Public API and behavior

- **Changed:** `Edges.between()`, `Edges.at_start()` and `Edges.at_end()` select extrusion edges from named contour segments. Combine selectors with `+`; overlapping selections are deduplicated.

## [Step 0064] - 2026-12-03

### Public API and behavior

- **Changed:** Resolve supported numbered-edge adjacency for edge modifiers.

## [Step 0063] - 2026-12-03

### Public API and behavior

- **Added:** Use ordinary Python `Enum` members as component creation-time inputs.

## [Step 0062] - 2026-12-03

### Public API and behavior

- **Changed:** Resolve composite cardinal support references, including `TOP`, for associative joins.

## [Step 0061] - 2026-12-03

### Infrastructure and tooling

- **Changed:** Require executable composition evidence for supported modeling combinations.

## [Step 0060] - 2026-12-03

### Dependencies and compatibility

- **Changed:** Qualified SolidCraft 0.54.1.

## [Step 0059] - 2026-12-03

### Internal implementation

- **Changed:** Reuse prepared SolidCraft runtime containers across compatible executions.

## [Step 0058] - 2026-12-03

### Public API and behavior

- **Changed:** Pass the original applied operation as a pattern source directly rather than requiring a named feature context.

## [Step 0057] - 2026-12-03

### Dependencies and compatibility

- **Added:** Experimental MitCAD adapter for a bounded set of operations. This is not full backend parity or general MitCAD support.

## [Step 0056] - 2026-12-03

### Public API and behavior

- **Changed:** Extended the supported Bracket and Hole modeling combinations and embedded-connector parity.

## [Step 0055] - 2026-12-02

### Public API and behavior

- **Changed:** `Shape.on(target, x=..., y=...)` supports symbolic dimensions and offsets for the qualified same-owner Box TOP/BOTTOM case; other relative placement paths remain numeric-only.

## [Step 0054] - 2026-12-02

### Internal implementation

- **Changed:** Share backend identity handling, execution and planar selection across CAD adapters.

## [Step 0053] - 2026-12-02

### Internal implementation

- Reorganized object-oriented frontend and intermediate representation ownership. Historical qualification evidence is unavailable; no new supported behavior claimed.

## [Step 0052] - 2026-12-02

### Public API and behavior

- **Changed:** Extended `Hole` and deferred face-reference support.

## [Step 0051] - 2026-12-02

### Documentation

- **Added:** Flat parametric M8 mounting-rail example.

## [Step 0050] - 2026-12-02

### Public API and behavior

- **Added:** `SlotArcCenter2D` and `SlotArcThreePoint2D` define curved slot profiles for the supported cuts.

## [Step 0049] - 2026-12-02

### Public API and behavior

- **Added:** Editable input parameters and derived expressions in model authoring.

## [Step 0048] - 2026-12-02

### Public API and behavior

- **Added:** `SlotCenterPoint2D`, `SlotCenterToCenter2D` and `SlotOverall2D` define straight slots using center-point, center-to-center or overall dimensions.

## [Step 0047] - 2026-12-02

### Public API and behavior

- **Added:** Dimensioned uppercase constants, for example `PITCH_MM = 100`, can participate in expressions without becoming editable model parameters.

## [Step 0046] - 2026-12-02

### Public API and behavior

- **Added:** `Cone` and `Torus` primitives and consistent radius/diameter dimensioning.

## [Step 0045] - 2026-12-02

### Public API and behavior

- **Changed:** Extend parametric primitive placement and report invalid geometry through backend diagnostics.

## [Step 0044] - 2026-12-02

### Public API and behavior

- **Added:** `RoundedRectangle2D`, `Ellipse2D` and `RegularPolygon2D` extend the planar shape constructors.

## [Step 0043] - 2026-12-02

### Public API and behavior

- **Added:** `Hole` family for drilling and related hole geometries.

## [Step 0042] - 2026-12-02

### Public API and behavior

- **Changed:** Linear, rectangular and circular body/sketch patterns support the documented alignment and reversal options; counts include the original and the original stays fixed.

## [Step 0041] - 2026-12-02

### Public API and behavior

- **Added:** `Edges.from_vertices()` and `Edges.from_profile()` select surviving extrusion edges by named vertices and profile segments; `body.vertices` and `body.segments` expose named references. Missing or ambiguous references are rejected.

## [Step 0040] - 2026-12-02

### Dependencies and compatibility

- **Changed:** Qualified SolidCraft 0.53.

## [Step 0039] - 2026-12-02

### Public API and behavior

- **Added:** Embedded connector support for execution through a host-supplied connector.

## [Step 0038] - 2026-12-02

### Public API and behavior

- **Added:** **Breaking change:** `Forge.load_model(source, *, filename=None)` compiles trusted Python source text or bytes rather than reading a path. Use `Forge.load_file_model(path)` for filesystem input.

## [Step 0037] - 2026-12-02

### Public API and behavior

- **Added:** `Shape.chamfer()` for equal and asymmetric chamfers on supported edges.

## [Step 0036] - 2026-12-02

### Public API and behavior

- **Added:** `Shape.fillet()`, `Edges` and cardinal aliases `TOP`, `BOTTOM`, `LEFT`, `RIGHT`, `FRONT`, `BACK` for supported edge rounding and selection.

## [Step 0035] - 2026-12-02

### Public API and behavior

- **Added:** `Feature`, `feature()`, and `Shape.linear_pattern()`, `rectangular_pattern()`, `circular_pattern()` and `path_pattern()` for body and named-feature patterns.

## [Step 0034] - 2026-12-02

### Public API and behavior

- **Added:** Exact sketch-profile selection through `SketchProfileSelection` and the existing sketch selection interface.

## [Step 0033] - 2026-12-01

### Public API and behavior

- **Added:** Associative `SketchPattern` operations and suppression.

## [Step 0032] - 2026-12-01

### Public API and behavior

- **Added:** Object-oriented model authoring and editable component parameters.

## [Step 0031] - 2026-12-01

### Public API and behavior

- **Added:** Function-root parameter binding and `num()` for numeric evaluation.

## [Step 0030] - 2026-12-01

### Public API and behavior

- **Changed:** Allow geometry to depend on parameter expressions instead of only fixed values.

## [Step 0029] - 2026-12-01

### Public API and behavior

- **Added:** `Parameter` and the foundational scalar expression interface.

## [Step 0028] - 2026-12-01

### Public API and behavior

- **Added:** `Path2D` with `Start`, `LineTo`, `LineBy`, directional line helpers, `ArcTo`, `ArcBy` and `Close` to define closed contours. General open paths and center/tangent arc forms are not included.

## [Step 0027] - 2026-12-01

### Public API and behavior

- **Added:** Per-vertex radius in `Polygon2D` points rounds line-to-line corners; impossible radii are rejected by SolidCraft.

## [Step 0026] - 2026-12-01

### Public API and behavior

- **Added:** `Polygon2D` with named points and semantic segment/vertex names.

## [Step 0025] - 2026-12-01

### Public API and behavior

- **Changed:** Sketch support planes and explicit through-cut extrusion behavior.

## [Step 0024] - 2026-12-01

### Public API and behavior

- **Added:** `Shape.face()` for selecting supported planar faces.

## [Step 0023] - 2026-12-01

### Public API and behavior

- **Changed:** Unify `Shape.rotate()` call forms for an axis/angle and ordered XYZ rotations.

## [Step 0022] - 2026-12-01

### Public API and behavior

- **Added:** `Shape.rotate()` rotates a solid.

## [Step 0021] - 2026-12-01

### Public API and behavior

- **Added:** `Shape.copy()` makes an independent body; `rename()` supplies a body name.

## [Step 0020] - 2026-12-01

### Public API and behavior

- **Added:** `Shape.mirror()` mirrors a solid.

## [Step 0019] - 2026-12-01

### Public API and behavior

- **Added:** Nested components and explicit occurrence names.

## [Step 0018] - 2026-12-01

### Public API and behavior

- **Added:** Place component occurrences independently.

## [Step 0017] - 2026-12-01

### Public API and behavior

- **Added:** Linked component copying, retaining a shared definition.

## [Step 0016] - 2026-12-01

### Public API and behavior

- **Added:** `@component` decorator for reusable model definitions.

## [Step 0015] - 2026-12-01

### Public API and behavior

- **Added:** `Component` context for model composition.

## [Step 0014] - 2026-12-01

### Public API and behavior

- **Added:** Execution diagnostics and logging.

## [Step 0013] - 2026-12-01

### Public API and behavior

- **Changed:** Independent root bodies produce separate physical bodies rather than implicit fusion.

## [Step 0012] - 2026-12-01

### Public API and behavior

- **Added:** `Extrude` creates 3D geometry from planar values and sketches.

## [Step 0011] - 2026-11-30

### Public API and behavior

- **Added:** Standalone `Sketch` and basic planar primitives.

## [Step 0010] - 2026-11-30

### Public API and behavior

- **Added:** Surface-relative `on()` and `align()` positioning.

## [Step 0009] - 2026-11-30

### Public API and behavior

- **Added:** Oriented object references and attachment.

## [Step 0008] - 2026-11-30

### Public API and behavior

- **Added:** Primitive `Anchor` origins and absolute body placement.

## [Step 0007] - 2026-11-30

### Public API and behavior

- **Added:** `Cylinder`, `Sphere`, `Axis` and `Vector` alongside the existing Box.

## [Step 0006] - 2026-11-30

### Public API and behavior

- **Added:** Ordered Boolean cut and intersection using `-` and `&`.

## [Step 0005] - 2026-11-30

### Public API and behavior

- **Changed:** Common `Shape` model composition and execution of composite bodies.

## [Step 0004] - 2026-11-30

### Public API and behavior

- **Added:** Centered Box, relative movement and Boolean joining using `+`.

## [Step 0003] - 2026-11-30

### Public API and behavior

- **Added:** Select `StubBackend` or a CAD backend for execution.

## [Step 0002] - 2026-11-30

### Public API and behavior

- **Added:** Execute a Box through a SolidCraft session.

## [Step 0001] - 2026-11-30

### Public API and behavior

- **Added:** Load a Box model without starting a CAD backend.

## [Step 0000] - 2026-11-30

### Infrastructure and tooling

- Initial shared tooling and repository bootstrap; no product qualification evidence available.
