# Changelog

Notable changes to CAD-Bridge Python Forge (CBPF), newest first.
Step identifiers are development checkpoints, not Python package release
versions. Dates identify the original integration or recorded closure of
each checkpoint, not a later archive migration or stable MAIN promotion.
Research, design and parked checkpoints do not claim new supported
functionality. Entries are reconstructed from historical design records and available API definitions.
They describe the intended supported changes and known limits, not an exhaustive
signature-level compatibility audit of every historical implementation.

## [Unreleased]

### Documentation

- **Added:** Consumer-oriented changelog and formal step-opening guidance.

## [Step 0137] - 2026-12-10

### Public API and behavior

- **Changed:** `Sketch.revolve()` with `axis=Axis.X`, `axis=Axis.Y` or `axis=Axis.Z` uses the sketch origin and the specified owner-coordinate direction on positioned or fixed-rotation construction planes. No signature change. Parameter-dependent translations are supported; editable rotations, attached/support-face sketches, open chains, patterned/multiple profiles and text are excluded. Standard-plane offset sketches still require a matching `AxisLine`; explicit eccentric or oblique coplanar `AxisLine` values remain supported.


## [Step 0136] - 2026-12-09

### Public API and behavior

- **Changed:** `Shape.linear_pattern()`, `rectangular_pattern()`, `circular_pattern()` and `path_pattern()` accept the original applied fillet or chamfer result as a single source in the Python model definition. Only exact receiver-spine identity is eligible; no recursive tool lookup or generated-name guessing. SolidCraft still rejects repetition of these modifiers: this is not support for executing fillet/chamfer patterns. Existing cut suppression, count behavior and signatures remain unchanged.


## [Step 0135] - 2026-12-09

### Internal implementation

- Design checkpoint only: reviewed operation composition and feature-reference design. No qualified software change.

## [Step 0134] - 2026-12-09

### Internal implementation

- Research checkpoint only: investigated rounded-slot construction and opening-edge selection. No qualified new API or selector.

## [Step 0133] - 2026-12-09

### Public API and behavior

- **Added:** Unary minus on `Axis.X`, `Axis.Y` and `Axis.Z` returns the corresponding negative unit `Vector`. Use `-Axis.Z` where a direction vector is accepted. Positive axes and operations requiring a principal `Axis` are unchanged. Existing operation-specific direction limits remain, including rejection of out-of-plane sketch-pattern directions.


## [Step 0132] - 2026-12-09

### Infrastructure and tooling

- **Changed:** Replace active model-group selection with direct test paths in branch-owned `build.yml`. Requests use paths relative to `tests/`; invalid, duplicate, unavailable or empty eligible selections are rejected. Exploratory requests narrow eligible primary SolidCraft tests without implicit smoke cases. Full Ready/permanent qualification remains governed by `ci.yml`; historical snapshots retain original group selection. No modeling API, runtime or test expectation change.


## [Step 0131] - 2026-12-09

### Documentation

- **Changed:** Functional specifications become the leading current product traceability source, linked to API, backend specification, verification and tests. Retire the obsolete initial repository requirements from current traceability while preserving historical records. Box and shape-composition behavior and their evidence are clarified; Python signatures and CAD implementation are unchanged.


## [Step 0130] - 2026-12-09

### Public API and behavior

- **Changed:** `feature()` and `Component.feature()` can identify a named single direct `Box` creation feature for an explicit `configure()` suppression column. A `True` cell suppresses that component's physical body and `False` restores it. Independent definitions support Front/Rear/Both/None without patterns; empty component and occurrence records persist. Linked occurrences of one shared definition cannot be suppressed independently. Automatic cut switches and the initially suppressed cut contract remain unchanged.
- The original S130 snapshot is rejected pattern-experiment evidence, not the corrected implementation. The corrected DEV acceptance is recorded separately in permanent qualification; the immutable snapshot was not rewritten.


## [Step 0129] - 2026-12-08

### Documentation

- **Added:** Assembly configuration examples use existing `Component.configure()`, `Parameter` and `at()` to switch a plate between four positions in a saved model without rebuilding Python. No new API or execution behavior; independent physical component suppression is not introduced by this example.


## [Step 0128] - 2026-12-08

### Public API and behavior

- **Added:** `Plane.move()` and `Plane.rotate()` create immutable reusable owner-local construction planes for sketches and `Shape.mirror()`. Owner-axis translation and ordered X/Y/Z rotation about the plane origin retain scalar dependencies and units. Standard planes and existing explicit sketch frames remain unchanged. Face-derived planes and unqualified revolve, loft and path-pattern combinations are not included.


## [Step 0127] - 2026-12-08

### Public API and behavior

- **Added:** Optional `auto_suppress=True` on `Sketch.linear_pattern()` suppresses the exclusive dependent cut when an editable count reaches zero and restores it when the count becomes positive. Initial count must be positive and includes the seed. Supports the final ordinary cut and eligible pre-fold sheet cut with one exclusive row. Mixed sketches, chains, explicit selected profiles and other dependencies are excluded. No separate switch statement or new input parameter is needed. Default behavior is unchanged.


## [Step 0126] - 2026-12-08

### Public API and behavior

- **Added:** `Compensation(fixed=..., relative=..., minimum=..., maximum=...)`, `grow()` and `shrink()` calculate per-side dimensional corrections using existing symbolic scalar operations. `grow(10, 0.1)` returns 10.2 mm and `shrink(10, 0.1)` returns 9.8 mm with the default `faces=2`; use `faces=1` for one side. Signed corrections and bounded immutable policies are supported; geometric dimension validity remains the caller's responsibility.
- **Added:** `ComponentProperties`, `with_properties()` and `with_compensation()` allow reusable component profiles. Declare `properties = ComponentProperties()` on a decorated model class to opt in. Compensation only affects dimensions explicitly adjusted by the model; it does not automatically offset geometry or propagate to children. Existing model definitions and material/appearance methods remain supported.


## [Step 0125] - 2026-12-08

### Internal implementation

- **Changed:** Stabilization preserves the S124 modeling signatures, authored intent, bindings, examples and geometry. No new CAD capability.

### Documentation

- **Changed:** Reorganize the API reference around modeling tasks and receivers; provide purpose, short usage and drawing/presentation summaries before full contracts. Preserve canonical links and existing executable examples.


## [Step 0124] - 2026-12-08

### Internal implementation

- **Changed:** Reuse exact topology observations for generated edge lineage and qualified applied-pattern response identities for cylinder, cone, extrusion and revolution. No new public modeling operation, global cache, runtime change or extension of eligibility.


## [Step 0123] - 2026-12-07

### Public API and behavior

- **Added:** `Assembly.with_exploded_view(name, *, scale=None, moves=None)`, `show_exploded(name)` and `show_assembled()` define and select document-level exploded presentations using existing occurrence identities. Automatic scaling and fixed world-coordinate XYZ translations in mm are supported without changing physical placements. Restore assembled presentation before interference inspection. Shared nested paths without independent placement, MitCAD, rotation/animation and symbolic exploded moves are not supported.


## [Step 0122] - 2026-12-07

### Public API and behavior

- **Changed:** `Shape.flange()` and `Shape.hem()` accept `Anchor`/`Edges` selectors for cardinal skin/rim pairs and unions. `Edges.from_profile("right", sides="top")` selects the named original profile segment on one sheet surface; `sides="bottom"` selects the other. Only surviving straight, unsplit original base edges are supported; newly formed flange boundaries and ambiguous or split edges are rejected. Fixed XYZ picks and the existing solid both-cap selector remain unchanged; `path_flange()` remains fixed-pick only.


## [Step 0121] - 2026-12-07

### Public API and behavior

- **Fixed:** `feature_suppress_when()` accepts parameter-free dimensioned constants and arithmetic expressions as fixed sheet drivers, in addition to numeric literals and editable `Parameter` inputs. Derived expressions depending on editable parameters remain unsupported; no artificial parameters are created. Ordinary-solid fixed switches are not introduced.


## [Step 0120] - 2026-12-07

### Public API and behavior

- **Added:** `AnchorFrame(origin, z, x)` and `Component.attach()`/`Occurrence.attach()` with `kind="revolute"`, `parent`, `child`, `value`, `limits` and `name` define a hinge between named or supported fixed explicit leaf frames. Endpoints must be exact sibling occurrences, with literal initial angle and limits. Saved assemblies retain motion and linked occurrence identity. Other joint kinds, symbolic/topology frames, joint chains and copying attached assemblies remain deferred; joint-free placement is unchanged.


## [Step 0119] - 2026-12-07

### Public API and behavior

- **Changed:** `feature_suppress_when(source, parameter, *, below)` accepts fixed numeric sheet inputs and independent switches on separate sheet definitions (one per definition). Fixed values choose the nominal cut state without hidden parameters or rules. Editable lengths still suppress below the threshold and restore at or above it; linked occurrences share the switch. Manual/automatic configuration combinations remain unqualified.


## [Step 0118] - 2026-12-07

### Internal implementation

- **Changed:** Split SolidCraft execution into session context, sketch, solid, assembly and parameter executors coordinated by the backend. Removed proven redundant observations while retaining identity and transition validation. Public authoring, geometry, ownership and parameter editing remain unchanged.


## [Step 0117] - 2026-12-07

### Dependencies and compatibility

- **Changed:** `SolidCraftConnector(..., allowed_paths=())` accepts an explicit keyword-only tuple of trusted native directory strings. The default grants only workspace access. Direct Python hosts relying on implicit environment grants must construct and inject the configured connector; the standalone CLI retains host environment compatibility. Embedded and scripted connectors do not apply that ambient policy. No modeling API or geometry change.


## [Step 0116] - 2026-12-07

### Public API and behavior

- **Changed:** Existing `Sketch.linear_pattern()` supports independent rows in a single full-depth cut on flat sheet before folding; counts include the original. Multiple independent sheet bodies and ordinary solids can coexist in one component without implicit fusion.
- **Changed:** `feature_suppress_when(source, parameter, below=...)` supports an ordinary full-depth XY cut on flat stock preceding folds. Declare the switch on the completed sheet, including within a reusable component. Initially absent cuts are recorded suppressed and restored by saved length edits. One switch per document; linked occurrences share it. Keep pattern counts positive. Zero-count patterns and multiple switches are not included.


## [Step 0115] - 2026-12-07

### Public API and behavior

- **Changed:** Qualified drawing tangent-edge behavior with the updated runtime.

### Dependencies and compatibility

- **Changed:** Qualified SolidCraft 0.57.0 in place of 0.54.1; the reference runtime container changes from v0.3.11 to v0.3.13.


## [Step 0114] - 2026-12-07

### Public API and behavior

- **Fixed:** `Shape.linear_pattern()` and `Shape.rectangular_pattern()` accept a count of one, including the original. The editable pattern remains present even when it adds no copies. Counts must be integers from 1 to 500; zero is not supported.
- **Added:** `Shape.set(**changes)` and `Component.set(**changes)` apply a final batch of parameter values after model construction. Numeric values use declared units; symbolic values retain dependencies. Construction values are retained. General configuration combinations, child targeting and verified rollback are not included.
- **Added:** `feature_suppress_when(source, parameter, *, below)` suppresses the final directly applied ordinary solid cut below an existing editable input threshold, restoring it at or above the threshold. Pass the original cutter or placed Hole; no explicit feature name is required. Construct the nominal cut active and keep pattern counts positive. The cut may not have later dependent operations; saved edits apply without Python replay.


## [Step 0113] - 2026-12-06

### Public API and behavior

- **Changed:** Ordinary `Hole`, `CounterboreHole`, direct `Cylinder` subtraction and finite sketch-extrusion cuts work in the supported sheet histories before or after forming. The sheet rule, ownership, flat-pattern behavior and parameter editing are preserved. No new sheet-specific cut API; the qualified flat through-cut feature-pattern restriction still applies.


## [Step 0112] - 2026-12-06

### Public API and behavior

- **Changed:** Sheet-metal creation and continuation support one linear sheet history per reusable component definition. Linked occurrences share the definition and rule; distinct rules remain separate on name collisions. Mixed raw sheet roots and new configuration combinations are not introduced. Existing public signatures remain unchanged.


## [Step 0111] - 2026-12-06

### Infrastructure and tooling

- **Changed:** Reused shell measurements, clarified reusable Hole test ownership and strengthened saved sketch-pattern center verification. Test-only milestone; public API, modeling implementation and examples are unchanged.


## [Step 0110] - 2026-12-06

### Public API and behavior

- **Added:** `Forge.set_import_paths()` and `get_import_paths()` configure ordered Python module directories for host model loading. Supports `*` and `**` globs, restores Python paths and module cache after loading, and resolves duplicate names using the first matching directory. An empty list clears the configuration. The CLI accepts repeated `--import-path`. No implicit discovery, package manager or embedded filesystem access.


## [Step 0109] - 2026-12-06

### Public API and behavior

- **Changed:** Ordinary full-depth physical cuts on flat sheet stock can contain disjoint round and slot profiles in one sketch/extrusion. Repeat that exact applied cut with `rectangular_pattern()` before `fold()`; retain sheet body and rule identity. This is physical geometry, distinct from `perforate()` annotation. General sheet Boolean and assembly compositions are not introduced.


## [Step 0108] - 2026-12-06

### Public API and behavior

- **Added:** `Component.with_drawing(target=None, *, name=None, template="iso-a4-part", sheet_name="Sheet 1", scale=None, gap_mm=20, views=None, properties=None, title_block=None, title_block_style=None, revision=None, notes=None, dimensions=None)` declares drawing presentation on the final occurrence. Drawing values describe views, notes, linear/radial/face dimensions and revisions. The method retains the component; geometry execution does not automatically create drawings.
- **Added:** `Forge.create_drawing()`, `create_drawings()`, `inspect_drawing()` and `export()` provide explicit drawing creation, inspection and model/drawing export. STEP/STL represent the current design. Use `num()` for explicit initial numeric drawing picks; supported associations survive subsequent edits. Embedded export is host-owned and is not supported by the guest.


## [Step 0107] - 2026-12-06

### Dependencies and compatibility

- **Changed:** **Breaking change:** the Python distribution changes from `forge-dev` to `cbpf`; the import namespace and CLI change from `forge` to `cbpf`. Update installation dependencies, imports and CLI invocations. The `Forge` engine class name is retained; no old import alias is installed. Historical snapshots retain their original package identities. No new modeling behavior.


## [Step 0106] - 2026-12-06

### Public API and behavior

- **Added:** `Shape.hem(edges=..., length=..., gap=None, flip=False)` folds selected edges back through 180 degrees. A supplied positive gap is twice the inner bend radius; omission uses the sheet rule default.
- **Added:** `Shape.path_flange(edge=..., path=..., radius=None)` consumes an owned completed open chain of 1–64 connected straight segments; arcs are not supported.
- **Added:** `Shape.perforate(diameter=..., pitch=..., margin=None, pattern="staggered")` creates manufacturing perforation annotations. Pitch must exceed diameter; square and staggered patterns are supported. Annotation affects flat-pattern/DXF and reported net material volume, not the physical 3D boundary representation.


## [Step 0105] - 2026-12-05

### Public API and behavior

- **Added:** `Sketch.line(start=..., end=...)` creates a completed straight open line. `Shape.fold(line=..., angle=90, fixed=None, position="centerline", flip=False)` consumes that line or two fixed points. The signed nonzero bend angle has magnitude below 180 degrees; the exact sheet body and rule are retained.
- **Added:** `Shape.flange(edges=..., height=..., angle=90, height_from=None, position=None, flip=False)` bends selected sheet edges using fixed XYZ picks and positive height and angle. Semantic edge selection, signed edge angles and general sheet compositions remain outside this initial scope.


## [Step 0104] - 2026-12-05

### Public API and behavior

- **Added:** `Sketch.sheet_metal(*, thickness, bend_radius, k_factor=0.5, rule_name=...)` creates a sheet body with an explicit editable sheet rule from a completed, unshifted, unrotated standalone XY sketch containing one closed profile. Thickness and inside bend radius must be positive; `0 < k_factor < 1`. The initial implementation supports one standalone sheet root and no sketch patterns.
- **Added:** `Sketch.chain(start=...)`, `line_to(end)`, `tangent_arc_to(end)` and `finish()` author a connected open chain. Tangent arcs require a preceding straight segment and a fixed endpoint. `contour_flange(distance=..., thickness=..., bend_radius=..., k_factor=0.5, rule_name=..., flip=False, reverse=False)` consumes the completed chain to create sheet material, not an ordinary extrusion. General allowance and optional direction combinations remain unqualified.


## [Step 0103] - 2026-12-05

### Internal implementation

- **Changed:** Consolidated remaining Path, text-sketch eligibility, plastic and hole option families, and component/occurrence parameter binding. Public modeling API and existing supported geometry remain unchanged.


## [Step 0102] - 2026-12-05

### Internal implementation

- **Changed:** Consolidate neutral symbolic pose, authored support and parameter-unit responsibilities. Public signatures, serialized intent, placement chronology, exact observed identities and existing editable-placement limits remain unchanged.

## [Step 0101] - 2026-12-05

### Internal implementation

- **Changed:** Consolidate backend operation planning, execution and response ownership. Public API, neutral serialized intent, established source/feature identity, geometry and runtime protocol remain unchanged; no newly supported modeling operation.

## [Step 0100] - 2026-12-05

### Public API and behavior

- **Added:** Decorated `@component` and `@assembly` factories expose `instance()`, `with_material(Material)` and `with_appearance(color)`. Compatible instance calls in the same authored owner share one definition; every fresh occurrence starts at identity, unlike `copy()` which inherits source pose. Ordinary factory calls remain independent. Reuse depends on factory identity, canonical immutable arguments, symbolic binding identity and presentation. Mutable/custom and variadic instance inputs are rejected. Factory presentation methods return new variants without mutating/building the original; separate colors use separate definitions. Factory colors accept opaque `#RRGGBB` and Red/Blue. An explicit selected editable instance root retains parameter binding.
- **Changed:** Bounded shell-relative face selection remains available after qualified additive patterns when exact surviving face lineage is observed; ambiguity still fails.

## [Step 0099] - 2026-12-05

### Internal implementation

- **Changed:** Assembly realization plans all definitions, dependency-ordered linked copies and captured placements across the document. Public signatures, serialized intent, parent-local transforms and copy-time pose remain unchanged. No new joint, symbolic placement or backend capability.

## [Step 0098] - 2026-12-05

### Public API and behavior

- **Changed:** `Shape.rectangular_pattern(source, ...)` supports immediate direct cylinder joins and exact face-attached sketch-extrusion joins as additive sources, retaining one receiving body and one repeated CAD feature. Pass the original applied tool or operation result; no required `feature()` context. Existing cut/Hole/revolve modes are preserved. Other new source/receiver combinations, intervening modifiers, arbitrary histories and composition of terminal body patterns remain deferred. SolidCraft 0.54.1 does not support Boss patterns; no geometric substitute is performed.

## [Step 0097] - 2026-12-05

### Public API and behavior

- **Added:** `Assembly(name, *, occurrence_name=None)` and `@assembly` define named reusable hierarchy boundaries containing component occurrences and nested assemblies. `a + b` composes siblings without joining material or creating mechanical joints; unnamed sums introduce no extra hierarchy nodes. Name a reusable group before moving/copying it. Existing component placement, linked copies and selected-root parameter binding apply. Supported associative positioning is joint-free; no general solver or public Placement class.

## [Step 0096] - 2026-12-05

### Public API and behavior

- **Added:** `Sketch.extrude(..., taper_deg=0)` and planar-profile `extrude(..., taper_deg=0)` support a signed draft angle strictly between -90 and 90 degrees for a finite one-sided rectangle/circle. Positive expands, negative contracts; zero retains straight extrusion. Through-all, symmetric/interval, explicitly picked regions and patterned taper are excluded.
- **Added:** `TaperedBox(length, width, height, from_z=..., inset=..., anchor=Anchor.CENTER, name=None)` creates a straight rectangular base and inward drafted top; `from_z` is measured from the bottom and `inset` is per side at the top. Uses joined exact extrusions rather than a sampled loft.
- **Changed:** `Component.at()`/`move()` and equivalent Occurrence methods accept fixed dimensioned constants and editable length expressions for the first placement of an identity occurrence; later symbolic composition/copy remains deferred. Explicit model roots bind editable numeric inputs of local or imported plain functions/decorated factories, including module aliases and factory presentation chains. Ordinary helpers and child defaults remain fixed.
- **Fixed:** Preserve distinct CAD labels, dependent mirror survivor identity and the current axial cap of a supported Box+Loft join for subsequent sketch cuts. Loft side/oblique datums and arbitrary composition remain deferred.

## [Step 0095] - 2026-12-05

### Public API and behavior

- **Fixed:** A finite cut can apply multiple independent closed regions in one detached explicit standard-plane sketch to the exact receiver. The tool must be unnamed, unshifted, uncopied and have no sketch patterns. Standalone multi-body extrusion, named/copied tools and split receiver results are not implied. No new public signature.

## [Step 0094] - 2026-12-05

### Public API and behavior

- **Added:** `Edges.between("Base", "Lip", faces=(Faces.RIGHT, Faces.BACK))` selects a new join edge by the original named receiver and tool and their ordered outward face directions. Supports uninterrupted combine-join history of independently realized named operands, including qualified rigid copied/mirrored operands. Direct-lowered primitive/face-extrusion joins, intervening modifiers, cut/intersection, split or ambiguous lineage remain unsupported.

## [Step 0093] - 2026-12-05

### Public API and behavior

- **Added:** `Material(name, *, density_g_cm3, color=None)` defines an immutable design-owned material; use a distinct name from built-in CAD materials. A completed `Component.with_material(material)` or `with_appearance(color)` sets defaults before copying, placing or exposing its definition. Direct single-body roots inherit defaults, with explicit body annotations taking precedence. Nested definitions remain independent and linked copies share presentation. No per-occurrence material or multi-body pattern defaults.

## [Step 0092] - 2026-12-05

### Public API and behavior

- **Added:** `Sketch(..., origin=None, rotation=None)` accepts an owner-local XYZ origin tuple with symbolic length coordinates and a fixed XYZ degree rotation applied in X-Y-Z order around that origin. Requires a standard plane and zero offset. Supports sketches and finite extrusion; symbolic rotation, revolve, loft and path patterns in these frames remain deferred. Existing standard offset and face/datum sketches are unchanged.

## [Step 0091] - 2026-12-04

### Internal implementation

- Parked investigation of asymmetric mirror/fillet saved round-trip; no accepted software snapshot or qualified new behavior.

## [Step 0090] - 2026-12-04

### Public API and behavior

- **Added:** `Shape.configure(*, active, columns, rows, drives=None)` and `Component.configure()` define a saved model's named rows from exact editable parameter and completed named-feature handles. Numeric cells use declared units; expression text is validated by the CAD backend. A boolean `True` suppresses a feature. Independent named `drives` provide parameter checkbox overrides. The active row is applied after geometry creation.
- **Added:** `feature(name, *, suppressed=False)` can start a named cut suppressed; history remains available to restore it. Completed components and occurrences expose `feature(name)` for exact feature references, including supported child paths. Linked occurrences share history and cannot be suppressed independently. No arbitrary multi-command or joint drive configuration.

## [Step 0089] - 2026-12-04

### Public API and behavior

- **Changed:** Verify valid editable corner radii and reject invalid tangent geometry. In particular, individually valid inner/outer radii can still leave a negative gap between adjacent tangent regions. The reported small guide geometry was shown to be invalid input, not a Forge defect; no automatic radius clamp, geometry approximation or solver bypass. No public signature change.

## [Step 0088] - 2026-12-04

### Public API and behavior

- **Added:** `Boss(d=..., h=..., hole_d=..., direction=...)`, `Lip(width=..., height=...)`, `Rest(width=..., height=..., length=..., along=..., direction=...)` and `SnapFit(length=..., thickness=..., width=..., catch_depth=..., catch_length=..., hook=..., direction=...)` author target-dependent plastic features. Place with `at(x,y,z)` at a literal point on the receiver, then apply using `body + feature`; dimensions may remain symbolic. `Boss.on(body.face(Faces.INNER_BOTTOM), x=0, y=0)` supports literal owner XY on the exact shell floor and follows saved wall edits. Other face-relative plastic features and symbolic position coordinates are not qualified.

## [Step 0087] - 2026-12-04

### Public API and behavior

- **Added:** `Faces.INNER_*`, `Faces.OUTER_*` and `Faces.RIM_*` identify supported shell-relative planar surfaces for `Shape.face()` and semantic edge selectors, e.g. `Edges.between(Faces.OUTER_BACK, Faces.RIM_TOP)`. Resolve exact observed surviving faces; ambiguous splits fail instead of choosing the largest face. Copy/mirror/rotation and ambiguous source planes remain unsupported. Code iterating over all `Faces` now sees additional members; cardinal-only consumers should explicitly select the six cardinal values.

## [Step 0086] - 2026-12-04

### Public API and behavior

- **Changed:** `Shape.rectangular_pattern(source, ...)` accepts an exact previously applied unnamed union of Cylinder and Cone cutters with relative moves. The ordered cuts are repeated together in one feature pattern, retaining symbolic dimensions, placement, count and pitch. Existing individual sources and whole-body patterns remain supported; mixed/named/copied composite tools, circular/path group patterns and independently selected multiple sources are not qualified.

## [Step 0085] - 2026-12-04

### Public API and behavior

- **Changed:** Plain numeric constants imported from Python modules can participate in dimensioned expressions without becoming editable parameters. A known length/angle supplies the canonical mm/degree role for a plain literal in the qualified arithmetic and ratio contexts. Imported names do not trigger suffix-based unit conversions; explicitly conflicting units and ambiguous products still fail. No new import hook or public helper.

## [Step 0084] - 2026-12-04

### Internal implementation

- **Changed:** Reconcile consumer examples, historical maintenance/evidence lookup and test ownership after the single-root migration. No public API or modeling behavior changes; existing performance holds remain.

## [Step 0083] - 2026-12-04

### Infrastructure and tooling

- **Changed:** Move the active package, API, examples and tests to the repository root; historical steps use immutable `snapshot/stepXXXX` tags rather than installable step directories. Install the selected source checkout from its root. Historical source pins remain valid; ordinary qualification no longer rebuilds every historical step.

### Dependencies and compatibility

- **Changed:** Distribution name becomes `forge-dev` instead of `forge-dev-step0082` (and the earlier step-specific names). Update installation/dependency metadata; `from forge import ...` and the modeling API remain unchanged.

## [Step 0082] - 2026-12-04

### Public API and behavior

- **Changed:** `Sketch(plane=body.top)` and other cardinal datums on supported finite standard-plane extrusions retain authored symbolic frames, including XY top/bottom, XZ front/back and YZ right/left. Historical cap datums survive subsequent finite joins/cuts on the same receiver and refer to the original extrusion rather than the current outer face. Simple unpatterned rectangle, rounded rectangle and circle extrusions also support side extrema; fixed rotations carry authored frames, and supported unions with matching normals retain symbolic outer support. Arbitrary contour sides, symbolic angular bases and general cut/intersection extrema are not inferred. Explicit `Shape.face()` selection remains distinct.

### Infrastructure and tooling

- **Changed:** Temporarily exclude Tube-family CAD tests and the ellipse Shell saved-edit test because of performance. Their implementation remains present; this checkpoint does not renew the earlier qualification for those cases.

## [Step 0081] - 2026-12-04

### Infrastructure and tooling

- **Changed:** Adopt the new test architecture while retaining original modeling coverage and public API. The transitional legacy CAD test root remains explicitly reported; no exemption from qualification or new modeling behavior.

## [Step 0080] - 2026-12-03

### Public API and behavior

- **Added:** `Loft(sections, *, name=None)` creates one solid from exactly two distinct completed same-owner standalone sketches, each with a single closed region on parallel principal planes at distinct signed normal offsets. Both section order and symbolic offsets are retained. An unnamed untransformed tool can join or cut an exact receiver using `+`/`-`. Rails, open sections, arbitrary frames and additional sections are unsupported.

## [Step 0079] - 2026-12-03

### Public API and behavior

- **Added:** `Sketch.revolve(*, axis, angle=360, sym=False, name=None)` revolves one closed profile from a completed standalone sketch around a coplanar owner-local axis, with positive sweep up to 360 degrees. `sym=True` divides total sweep equally to both sides. Standard-plane `Sketch(..., offset=0)` accepts a signed symbolic normal displacement; a shifted plane requires matching `AxisLine(direction, origin=...)` with a fixed Axis/Vector direction. Unnamed untransformed revolve tools can be joined/cut using `+`/`-` and used as direct applied pattern sources. Other transformed or attached tool combinations are not included.

## [Step 0078] - 2026-12-03

### Public API and behavior

- **Added:** Placed holes support `copy()`, `move()`, `at()` and `rotate()` and ordered composition using `+`. Rotation uses fixed principal-axis/angle or keyword XYZ degrees about the first entry, transforming entry points and drill directions. Composition and rotation require explicit drilling directions. Add the resulting intent to a Shape to execute individual drilling features; the group is not a feature-pattern source. Exact face-attached holes cannot be copied, transformed or composed. Symbolic lengths and hole options remain editable.

## [Step 0077] - 2026-12-03

### Public API and behavior

- **Added:** `Tube(d=..., wall=..., h=..., axis=Axis.Z, anchor=Anchor.CENTER)` opens both ends of a cylinder with constant inward wall thickness. `RectTube(width, depth, wall, h, *, anchor=Anchor.CENTER)` similarly shells a box. `OvalTube(width, depth, wall, h, *, anchor=Anchor.CENTER)` shells an exact ellipse extrusion; width must exceed depth and wall must be below the minimum radius of curvature. Use Tube for equal diameters. Dimensions and anchors remain symbolic; see S0082 for the later performance hold.

## [Step 0076] - 2026-12-03

### Public API and behavior

- **Added:** `Polygon2D.copy()` and `Path2D.copy()` create independent contours preserving names, exact arcs, corner radii and symbolic dimensions. Inside an active Sketch each copy is a distinct entity; closed/foreign sketches cannot be modified. `mirror(Axis.X)` reflects Y and `mirror(Axis.Y)` reflects X in local coordinates; inside a sketch it affects only the receiver, outside it returns a new value. Copy first to retain the original. Unlike `Sketch.mirror()`, this creates no associative mirror relationship.

## [Step 0075] - 2026-12-03

### Public API and behavior

- **Changed:** `Edges.between("bevel", "a")` can select shared surviving edges between a named modifier's generated faces and an original profile segment's side face. Both names must resolve on the same material history; stale, colliding or nonadjacent names fail. Existing profile/profile connectivity remains supported.

### Infrastructure and tooling

- **Changed:** Separate primary, extended and retired test inventories; complete production model comparisons move to extended, with small feature regressions retained in primary. MitCAD runtime tests are retired from active qualification; this does not establish continuing MitCAD compatibility.

## [Step 0074] - 2026-12-03

### Public API and behavior

- **Added:** `SlotCenterPoint2D`, `SlotCenterToCenter2D` and `SlotOverall2D` support parameter-dependent translation of fixed local diagonal slots. Independent symbolic diagonal endpoints remain unsupported.
- **Fixed:** `Sketch.mirror(source, axis)` returns a handle containing only the reflected copies, not the original. Chaining mirrors no longer duplicates the first source. Linear, rectangular and circular pattern handles still include their original; chained operations bind initial observed curves, not future added instances.

## [Step 0073] - 2026-12-03

### Public API and behavior

- **Changed:** `Sketch.extrude(through_all=True)` supports same-owner Box-derived top/bottom cardinal datums as well as existing explicit Face support. Centered datums use actual equivalent face history; supported moved datums retain their authored frame and symbolic support height with an associative construction plane. The tool must still be subtracted from the exact receiver. Arbitrary rotated owners and side datums are not included.

## [Step 0072] - 2026-12-03

### Public API and behavior

- **Added:** `Shape.shell(thickness, *, open=Faces.TOP)` removes one or more distinct cardinal faces and creates a constant inward wall. `open` accepts one `Faces` value or a list/tuple; openings must resolve to unique planar faces. Thickness is positive in mm. Duplicate or impossible openings/thickness fail. No outward shell or sealed voids.

## [Step 0071] - 2026-12-03

### Public API and behavior

- **Added:** `Text2D(text, *, height=6, font="DejaVu Sans Bold")` authors one nonblank printable ASCII single-line text entity in an attached face sketch for finite engraving or raised text. Height is capital height in mm; `move()` offsets the baseline. Material regions retain the holes inside characters. Standalone multi-body text extrusion is deferred.

## [Step 0070] - 2026-12-03

### Public API and behavior

- **Changed:** `Hole.on()` supports TOP/BOTTOM on independent positive or negative `Plane.XY` sketch extrusions, including countersinks. The outward cap determines the default inward drilling direction, regardless of extrusion sign. On an unshifted XY extrusion's bottom face, use `y=-world_y` for the matching world point. Non-XY extrusions and generalized rotated local references remain unqualified.

## [Step 0069] - 2026-12-03

### Public API and behavior

- **Added:** `Shape.with_material(name, *, density_g_cm3, color=None)` assigns a design-owned material with fixed density and optional opaque RGB hex color. `Shape.with_appearance(color)` sets final display color independently of physical material. Explicit appearance overrides material color; matching materials are reused and conflicting definitions fail. Independent body copies inherit presentation. Apply after geometry; MitCAD rejects annotated shapes.

## [Step 0068] - 2026-12-03

### Public API and behavior

- **Added:** `Shape.fillet(..., name=None)` and `Shape.chamfer(..., name=None)` accept an operation label independent of the body name. `Edges.from_operation("outer_corner", faces=(Faces.TOP,))` selects surviving cap boundaries generated by that exact ancestor operation. Missing or partially lost face lineage fails; renamed/split faces, copy/join and arbitrary generated topology are not qualified.

## [Step 0067] - 2026-12-03

### Public API and behavior

- **Added:** `Shape.fillet(..., tangent_chain=False)` and `Shape.chamfer(..., tangent_chain=False)` expose a keyword-only option. Set `True` to include smooth tangent continuations of selected edges in SolidCraft; default exact-edge selection is unchanged. MitCAD rejects `True`; asymmetric chamfer flip restrictions remain unchanged.

## [Step 0066] - 2026-12-03

### Public API and behavior

- **Changed:** **Breaking change:** Standard planes use local axes XY=(+X,+Y), XZ=(+X,+Z), YZ=(+Y,+Z), giving normals +Z, -Y and +X. XZ previously used local vertical -Z and positive extrusion toward +Y. To preserve previous world geometry, reverse affected XZ local vertical coordinates/directions and signed extrusion distances. Attached face/reference sketches keep their existing frames; solid reflection planes remain unchanged.

## [Step 0065] - 2026-12-03

### Public API and behavior

- **Added:** `Edges.at_start("segment")` and `Edges.at_end("segment")` select the extrusion edge at a directed segment endpoint. `Edges.between("a", "b")` uses exact shared contour connectivity; argument order does not matter. Combine semantic selectors with `+` for one modifier; overlapping observed edges are deduplicated. Fixed XYZ pick lists cannot be combined with semantic selectors. Unsupported or stale names fail explicitly.

## [Step 0064] - 2026-12-03

### Public API and behavior

- **Fixed:** Edge modifiers resolve observed numbered and nested face adjacency after previous blends and cuts, including the supported Wall Hook fillet/chamfer/hole sequence. Existing selector signatures and defaults are unchanged. Ambiguous adjacency still fails; arbitrary stepped or coplanar face selection is not added.

## [Step 0063] - 2026-12-03

### Public API and behavior

- **Added:** `@component` accepts Python `Enum` and `IntEnum` members as creation-time choices through class fields, defaults, constructor inputs and overrides. Member identity is preserved, and only the selected branch authors features. No editable CAD enum parameter or feature-suppression mechanism is created. Numeric parameter binding is unchanged.

## [Step 0062] - 2026-12-03

### Public API and behavior

- **Changed:** `Shape.on(target, x=..., y=...)` can place a Cartesian Box or Cylinder on the unique highest planar TOP support of a live same-owner joined receiver, preserving symbolic dimensions and offsets. `Hole.on(body.top)` resolves the unique highest outward planar support. Equal-height highest faces or missing support fail. `body.face(Faces.TOP)` still requires a unique planar normal match and does not choose the highest surface. Other composite orientations and relative reference paths remain bounded by existing restrictions.

## [Step 0061] - 2026-12-03

### Infrastructure and tooling

- **Changed:** Composition verification derives supported combinations from executable cases, exact test results and runtime provenance rather than manually declared success. This adds no modeling API and does not claim exhaustive coverage of operation combinations.

## [Step 0060] - 2026-12-03

### Dependencies and compatibility

- **Changed:** Qualified SolidCraft 0.54.1 with runtime container v0.3.11 in place of SolidCraft 0.53.0/v0.3.10. Modeling API unchanged. Migration evidence includes a saved 0.53 modeled standard-thread hole; arbitrary custom thread compatibility is not claimed.

## [Step 0059] - 2026-12-03

### Internal implementation

- **Changed:** Qualification reuses one prepared CAD runtime container per runtime role while retaining independent CLI processes and private working environments. Product API and runtime pins are unchanged; no persistent shared CAD document or parallel CAD execution is introduced.

## [Step 0058] - 2026-12-03

### Public API and behavior

- **Added:** `Shape.linear_pattern(source=None, *, count=..., spacing=..., ...)` and rectangular/circular/path counterparts accept the exact previously applied Hole or cut tool/result directly as the pattern source. For through-all sketch cuts retain the extrusion tool in a variable, subtract it, then pass that same tool to the pattern. Omit the source for a whole-body pattern. Legacy `feature=` naming remains available but is mutually exclusive with `source`; arbitrary modifier, copied-body and multi-source histories and per-instance suppression are not qualified.

## [Step 0057] - 2026-12-03

### Dependencies and compatibility

- **Added:** Experimental MitCAD 0.79.0 adapter supports an unshifted bottom-anchored Box, literal vertical fillet and centered simple TOP through-all Hole, with literal mm parameters and saved-design edits. Uses independent CAD commands and document lifecycle. Screenshot and broader geometry are unsupported; this is not SolidCraft parity. Existing SolidCraft API remains unchanged.

## [Step 0056] - 2026-12-03

### Public API and behavior

- **Changed:** **Breaking change:** The Hole family replaces `Depth.THROUGH_ALL` with `through_all=True`; `Depth` is no longer exported. Omitting both `depth` and `through_all` still creates a through-all hole. A positive `depth` creates a blind hole; `through_all=False` requires a positive depth, and `through_all=True` cannot be combined with depth. `Hole.at(x,y,z)` may omit `direction` to resolve the inward normal from one actual planar face interior. Missing or ambiguous edge/corner entries fail; saved edits do not rerun this initial guard.
- **Added:** `Edges.between("a", "b")` selects the extrusion edge at the shared vertex of two exact named contour segments. Missing or ambiguous surviving edges fail.
- **Fixed:** Embedded connector preserves successful responses containing null feature diagnostics without suppressing actual errors.

## [Step 0055] - 2026-12-02

### Public API and behavior

- **Changed:** `Shape.on(target, x=..., y=...)` supports editable target/child Box dimensions and face-local offsets for same-owner TOP/BOTTOM placement. Saved edits preserve the supported relative position and both body identities. Other reference placement paths remain numeric-only; this is not generalized associative `attach()` or `align()` support.

## [Step 0054] - 2026-12-02

### Internal implementation

- **Changed:** Shared ordered body identity/membership and actual planar selection handling across backend adapters without changing the public Forge API, connectors or modeling contract. No new generalized reference-frame or MitCAD support is claimed.

## [Step 0053] - 2026-12-02

### Internal implementation

- Reorganized frontend and intermediate representation ownership into operation, component and primitive domains; public modeling imports, authored-origin rules and serialized types were intended to remain unchanged. Historical qualification evidence is unavailable; no new supported behavior claimed.

## [Step 0052] - 2026-12-02

### Public API and behavior

- **Changed:** **Breaking change:** Apply target-dependent holes using `body + Hole(...)` (including `CounterboreHole`, `CountersinkHole`, `ThreadedHole` and placed variants) instead of `body - Hole(...)`; subtraction of a hole operation is now rejected. Ordinary subtraction of solid cutters is unchanged. The hole operation still removes material; `+` adds the drilling feature to the receiver history.
- **Added:** Hole constructors support radius/diameter alternatives (`d=` or `r=`, with corresponding recess alternatives), retaining symbolic dimensions. Exact receiver identity and through-all drilling are preserved. Face-relative placement supports bounded frame-preserving history; stepped/multiple faces, generalized rotated/composite frames and broader hole composition remain deferred.

## [Step 0051] - 2026-12-02

### Documentation

- **Added:** A flat parametric M8 mounting-rail example uses `SlotOverall2D`, three associative sketch patterns, a fixed dimensioned pitch and one editable length. No folded sheet-metal geometry or new public API is introduced.

## [Step 0050] - 2026-12-02

### Public API and behavior

- **Added:** `SlotArcCenter2D(center, start, width, *, end=None, sweep=None)` uses center and start to define radius; specify exactly one end direction or positive counterclockwise sweep in degrees. Symbolic radius/sweep are bounded to the qualified fixed-center, positive-X-start case. `SlotArcThreePoint2D(start, through, end, width)` accepts three fixed centerline points, including major and clockwise arcs; width may be symbolic. Width is the full cap diameter. Both support closed profiles for extrusion and cuts.

## [Step 0049] - 2026-12-02

### Public API and behavior

- **Changed:** **Breaking change:** Only direct public numeric assignments automatically declare named input parameters. Assigning a symbolic expression or another `Parameter` now retains the expression/identity without adding a named dependent parameter or alias to the saved table. Use `Parameter("derived_mm", expression)` to preserve an intentionally named dependency. Geometry remains associative.

## [Step 0048] - 2026-12-02

### Public API and behavior

- **Added:** `SlotCenterPoint2D(center, end, width)` uses the midpoint and one cap center; `SlotCenterToCenter2D(p0, p1, width)` uses both cap centers; `SlotOverall2D(p0, p1, width)` uses overall axial endpoints (distance must exceed width). Width is the full cap diameter in mm. Fixed points may have any direction; symbolic endpoints must lie on a shared horizontal or vertical axis. Saved edits preserve the authored length convention.

## [Step 0047] - 2026-12-02

### Public API and behavior

- **Added:** Direct uppercase numeric module assignments with recognized length or angle suffixes (e.g. `PITCH_MM = 100`) retain units as fixed dimensioned expressions without appearing as editable parameters. Module constants work in function and class model roots. Unsuffixed uppercase values remain plain Python numbers; local/class assignments and nonliteral uppercase assignments are not automatically wrapped.

## [Step 0046] - 2026-12-02

### Public API and behavior

- **Added:** `Cone(d=... | r=..., h=..., top_d=... | top_r=..., ...)` creates a cone or frustum; omit both top dimensions for an apex, or supply zero explicitly. Base size and height must be positive. Parameter edits changing an apex into a planar face are not qualified. `Torus(major=..., minor=..., anchor=Anchor.CENTER, name=None)` creates a Z-axis ring torus with radii satisfying `0 < minor < major`. Both retain symbolic anchors; relative datum attachment is deferred.
- **Added:** `Circle2D` and `Cylinder` accept either `d=` or `r=`. `Sphere` accepts `r=` or `d=` in addition to the existing positional radius or `radius=`. Do not mix alternative size arguments; conversion preserves parameter dependencies. Existing radius/diameter forms remain valid.

## [Step 0045] - 2026-12-02

### Public API and behavior

- **Fixed:** Box, Cylinder and Sphere keep their selected `anchor` at the intended position when editable dimensions change. Using `at(..., anchor=...)` with a different anchor, followed by `move()` or `rotate()`, keeps placement dependent on the dimensions instead of freezing the initial coordinates. No signature change. Relative `attach()`, `on()` and `align()` still require numeric reference positions. Unsupported geometry or placement produces a diagnostic.

## [Step 0044] - 2026-12-02

### Public API and behavior

- **Added:** `RoundedRectangle2D(length, width, *, radius)` creates a centered rounded rectangle. The radius must be positive and less than half the shorter side. `Ellipse2D(length, width)` uses local X/Y diameters; edits that swap the major/minor axes or make them equal have not been verified. `RegularPolygon2D(sides=..., across_flats=... | across_corners=...)` requires exactly one size and a fixed even side count from 4 to 200; parameter-driven center movement has not been verified. All three profiles can be used in sketches and extrusions; named contour references are not provided.
- **Removed:** **Breaking change:** Replace `segment_names()` and `vertex_names()` with `.segments.names` and `.vertices.names` on named profiles.

## [Step 0043] - 2026-12-02

### Public API and behavior

- **Added:** Drill a body using `Hole(d=..., depth=Depth.THROUGH_ALL, direction=None)`. Supply a positive depth for a blind hole. `CounterboreHole` adds `counterbore_d` and `counterbore_depth`; `CountersinkHole` adds `countersink_d` and `countersink_angle=90`; `ThreadedHole(thread="M6", ...)` creates a tapped hole, with a cosmetic thread unless modeled. Use `hole.at(x,y,z)` with an explicit inward direction and an entry point on the body surface, or `hole.on(target, x=0, y=0)` with face-local coordinates that follow changes to the body. Apply with `body - hole` in this step (changed in S0052). Hole operations are not standalone solid cutters. Missing or ambiguous faces and references to a different shape fail.

## [Step 0042] - 2026-12-02

### Public API and behavior

- **Changed:** **Breaking change:** Linear, rectangular and circular sketch, body and feature patterns replace `alignment="left"` and `"right"` with `"start"` and `"end"`. `"center"` is unchanged. The default changes from `"right"` to `"start"`. Review explicit alignment values to place the original at the intended end of the pattern. The original stays fixed and is included in the count. `reversed=True` reverses placement, including the side with the extra copy for even centered counts. Rectangular patterns accept pairs. Path patterns have no alignment argument. General feature mirrors and groups of multiple features are not supported.

## [Step 0041] - 2026-12-02

### Public API and behavior

- **Added:** Read named vertices and segments through `body.vertices` and `body.segments`. Use `.names` for the ordered names or `["name"]` to select a reference. Planar profiles provide the same collections. `Edges.from_vertices()` selects the extrusion edges at named vertices; `Edges.from_profile("a", sides="both")` selects the named profile edge at both ends of the extrusion. Pass names or reference objects. Selection fails if an edge is missing or ambiguous. Selection after rigid transformations, renaming and supported cuts of a single-contour extrusion has been tested; arbitrary changes to body topology have not.

## [Step 0040] - 2026-12-02

### Dependencies and compatibility

- **Changed:** Upgrade from SolidCraft 0.50.0 to 0.53.0 using runtime container v0.3.10. Modeling and application APIs are unchanged. The standalone connection handles server notifications separately from command replies. Keep original 0.50.0 files if they must still open in that version: files saved by 0.53 use design format 76 and require 0.53 or newer. `chamfer(flip=True)` is still unsupported; operation inside a plugin host is tested separately.

## [Step 0039] - 2026-12-02

### Public API and behavior

- **Added:** Run CAD commands inside a host application with `SolidCraftBackend(connector=EmbeddedConnector(host_run))`. The synchronous callback accepts a command name and JSON arguments and returns JSON. It does not start a subprocess or perform an MCP handshake. Opening or closing Forge does not create, reset or close the host's CAD document. Saving files and screenshots through this connector are not supported; the host handles saving, permissions and rollback. Full plugin-host operation has not been verified.

## [Step 0038] - 2026-12-02

### Public API and behavior

- **Changed:** **Breaking change:** `Forge.load_model(source, *, filename=None)` now accepts trusted Python source text or bytes, not a file path. Use `Forge.load_file_model(path)` to load a file. `filename` labels error messages (default `<model>`); it does not open a file. There is no automatic path detection or compatibility alias. Both methods compile the same Python model definition.

## [Step 0037] - 2026-12-02

### Public API and behavior

- **Added:** `Shape.chamfer(distance, *, distance2=None, flip=False, edges=Edges.VERTICAL)` bevels selected edges. Supply a second positive setback for an asymmetric chamfer. Both distances may be parameter expressions. Edge selection works as with fillet. SolidCraft 0.50.0 rejects `flip=True`; reversed bevel orientation has not been tested successfully. Tangent edges are not included automatically.

## [Step 0036] - 2026-12-02

### Public API and behavior

- **Added:** `Shape.fillet(radius, *, edges=Edges.VERTICAL)` rounds selected edges. Radius is a positive dimension in mm and may be a parameter expression. Select vertical, horizontal, parallel or all edges, intersections of two named faces or the boundary of a face using `Edges` and the directions `TOP`, `BOTTOM`, `LEFT`, `RIGHT`, `FRONT`, `BACK`. Fixed XYZ points on edges are also accepted. A curved edge is selected as horizontal only if it lies on the required plane. Tangent edges are not included automatically.

## [Step 0035] - 2026-12-02

### Public API and behavior

- **Added:** Name one cut with `feature(name)` to obtain a `Feature` reference; define the cutting tool before entering the context. Pass `feature=...` to `Shape.linear_pattern()`, `rectangular_pattern()`, `circular_pattern()` or `path_pattern()` to repeat that cut. Without this argument, the pattern creates separate bodies that cannot be used in further modeling operations. Counts include the original. `path_pattern(path=..., count=..., spacing=..., feature=None)` follows one unrounded closed Polygon2D or Path2D contour in a completed standard-plane sketch; the copies keep their orientation. Individual instance suppression and feature configuration are not supported.

## [Step 0034] - 2026-12-02

### Public API and behavior

- **Added:** `Sketch.extrude(..., profiles=[(x,y), ...])` extrudes the closed regions containing the specified points in sketch coordinates. For concentric boundaries, the points distinguish the inner disk from the surrounding material. The points are not selection radii. For a rectangular pattern of one circle, `select(indices)` and `exclude(indices)` return a `SketchProfileSelection` for `profiles=...`. Indices are zero-based and select the original grid positions without changing the sketch curves. New positions created by edits are not added automatically; deleting selected curves can invalidate the extrusion. Circular and mixed-pattern selection is not supported.

## [Step 0033] - 2026-12-01

### Public API and behavior

- **Added:** `Sketch.linear_pattern(source, count=..., spacing=..., direction=Axis.X, alignment="right", reversed=False)` makes a row; `rectangular_pattern(source, count=(nx, ny), spacing=..., alignment=..., reversed=..., suppress=None)` makes a grid. Counts include the original and may be parameter expressions. Grid spacing can be one pitch or an X/Y pair. `Sketch.circular_pattern(source, count=..., center=None, angle=360, ...)` uses a fixed center in sketch coordinates (the origin by default). A full turn divides the angle by count; a partial turn divides by count minus one. `Sketch.mirror(source, axis)` creates mirrored copies constrained about local X or Y.
- **Added:** A rectangular pattern of one circle supports `suppress=[(i,j), ...]` to turn selected generated positions into construction geometry. The original cannot be suppressed, and a suppressed grid cannot be used to create another pattern. Suppression is lost if an edit deletes and recreates the affected circles. Use a single value or a pair for alignment and reversal; there are no separate second-axis arguments.

## [Step 0032] - 2026-12-01

### Public API and behavior

- **Added:** With `model = Plate(...)` and a locally defined `@component` class, public numeric class fields and constructor arguments used by geometry become editable parameters. Defaults in child components stay fixed; passed parameters keep their dependencies. Use `Parameter("left__depth_mm", 40)` for a separately named child dimension. Linked copies share the definition's parameters; separate parameter names must be unique across the model. Automatic include, alias and wildcard selection and class models that return only a body are not yet supported.

## [Step 0031] - 2026-12-01

### Public API and behavior

- **Added:** With `model = local_function(...)` at module level, numeric arguments and defaults used by geometry become editable parameters. A supplied `Parameter` is reused rather than duplicated. Ordinary helper functions, bare calls, imported or decorated functions and functions with variadic arguments do not use this automatic parameter selection.
- **Changed:** **Breaking change:** Replace imports and calls to `pv()` with `num()`. It reads the numeric value in mm or degrees without changing the original expression. Assigning its result to a public variable may create another editable parameter; use an underscore-prefixed or uppercase variable when a fixed Python value is needed.

## [Step 0030] - 2026-12-01

### Public API and behavior

- **Changed:** Use parameter expressions for sketch dimensions, polygon/path coordinates and corner radii, scalar extrusion distances and supported translations and rotations. The parameter table keeps the declared units; calculations and `pv()` use mm and degrees. Expressions for extrusion start/end intervals, anchors and origin-dependent placement after a parameter-driven move are not yet supported.
- **Added:** `cadmath.min`, `max`, `sqrt`, `abs`, `round`, `floor` and `atan` keep calculations dependent on the input parameters. `sqrt`, `round` and `floor` require unitless input; `atan` returns degrees. Unlike Python's `round`, `cadmath.round` rounds halfway values away from zero.

## [Step 0029] - 2026-12-01

### Public API and behavior

- **Added:** `Parameter(name, value, *, unit=None)` and direct public numeric assignments at module level define editable model parameters. Only values used by geometry appear in the CAD parameter table. Names beginning with an underscore and uppercase constants are not added automatically. Use `pv()` to read the current numeric value, or `half()` and `midpoint()` to keep calculations dependent on the original parameters. Centered Box, Cylinder and Sphere support length parameters in mm and unitless scale factors. Other anchors, sketches, transformations, unit conversions and component-local parameters are not yet supported. Editing a saved CAD parameter does not rerun Python.

## [Step 0028] - 2026-12-01

### Public API and behavior

- **Added:** `Path2D(elements)` defines a closed contour using `Start`, `LineTo`, `LineBy`, `Left`, `Right`, `Up`, `Down`, `ArcTo`, `ArcBy` and `Close`. `ArcTo(through=..., end=..., name=None)` defines an arc through three points in absolute sketch coordinates; `ArcBy` uses relative coordinates. Named segments and corner radii work as with Polygon2D. Open paths and center- or tangent-defined arcs are not supported in this step.

## [Step 0027] - 2026-12-01

### Public API and behavior

- **Added:** Round individual `Polygon2D` corners with `(x, y, radius)` or `(name, (x, y, radius))`. Each radius defines a tangent arc between the two adjoining straight edges. Corner and edge names are kept. Existing XY points remain valid. A radius that cannot fit is rejected rather than reduced automatically.

## [Step 0026] - 2026-12-01

### Public API and behavior

- **Added:** `Polygon2D(points)` creates a closed polygon from ordered XY points. Use `(name, (x, y))` for a named point and its outgoing edge; named and unnamed points may be mixed. The last point connects back to the first automatically. `segment_names()` and `vertex_names()` return the names in contour order without a CAD connection.

## [Step 0025] - 2026-12-01

### Public API and behavior

- **Changed:** `Sketch(plane=...)` accepts a standard `Plane`, a named reference plane on a shape or a `Face`. Sketch coordinates follow the selected plane. `Sketch.extrude(through_all=True)` defines a cut through the entire thickness of the body to which the face belongs. Subtract the extrusion from that exact body. Do not supply `distance` or `dir` with `through_all=True`. The method does not create an infinite standalone solid; finite extrusions are unchanged.

## [Step 0024] - 2026-12-01

### Public API and behavior

- **Added:** `Shape.face(Faces.TOP)` selects a planar face whose outward normal matches the specified direction in component coordinates. It returns a `Face` reference to that particular shape, not a bounding-box plane or a CAD face index. The selection fails if there is no matching face or more than one match. Using the face as a sketch plane becomes available in S0025.

## [Step 0023] - 2026-12-01

### Public API and behavior

- **Changed:** **Breaking change:** `Shape`, `Component` and `Occurrence` now accept the same rotation syntax: `rotate(Axis.Z, 45)`, `rotate(axis=Axis.Z, angle=45)` or keyword-only XYZ angles in degrees. Replace positional XYZ component/occurrence calls from S0018–S0022 with `rotate(x=..., y=..., z=...)`. Do not mix the two forms or omit the angle in axis-angle form. Shape rotation returns a new shape; component and occurrence rotation changes the existing occurrence.

## [Step 0022] - 2026-12-01

### Public API and behavior

- **Added:** `Shape.rotate(Axis.Z, 45)` or `Shape.rotate(x=..., y=..., z=...)` rotates geometry in degrees around the shape's own origin. XYZ rotations use the containing component's axes in X-Y-Z order. The pivot, body name and body identifier remain unchanged; zero angles leave the shape unchanged. Arbitrary axes and custom pivots are not supported. Component placement is unaffected.

## [Step 0021] - 2026-12-01

### Public API and behavior

- **Added:** `Shape.copy(*, name=None)` makes an independent copy of a final body; the original is kept when working inside a model or component. `Shape.rename(name)` returns a shape with the same geometry and a new name. Assign the returned shape before using it in further operations. Primitive constructors and extrusions accept `name=...`; `Shape.name` returns the supplied name or `None`, rather than the automatically assigned CAD identifier. Unlike component copies, body copies do not share a definition.

## [Step 0020] - 2026-12-01

### Public API and behavior

- **Added:** `Shape.mirror(plane)` reflects a body across `Plane.XY`, `Plane.XZ` or `Plane.YZ` through the local coordinate origin of the containing component. The mirrored body replaces the original in the final model, while the CAD feature history is kept. Component and occurrence placement is not mirrored.

## [Step 0019] - 2026-12-01

### Public API and behavior

- **Added:** Components can contain other component occurrences. `Component(name, occurrence_name=...)`, `@component(name=...)`, factory `name=...` and `copy(name=...)` distinguish definition names from occurrence names. `Component.child(name)` and `Occurrence.child(name)` return read-only child references. A missing or ambiguous name raises an error. No joint solver or locking is provided.

## [Step 0018] - 2026-12-01

### Public API and behavior

- **Added:** Position components and occurrences with relative `move(x=..., y=..., z=...)`, relative `rotate(x=..., y=..., z=...)` in degrees, or absolute `at(x=0, y=0, z=0, *, rotation=None)`. Supply an XYZ rotation tuple to set the orientation, or omit it to keep the current orientation. These methods change the existing occurrence, not the shared component definition. Copies inherit the position and orientation at the time of copying and can then be moved independently.

## [Step 0017] - 2026-12-01

### Public API and behavior

- **Added:** `Component.copy()` and `Occurrence.copy()` create linked copies of the same component definition without rebuilding its geometry. Copies start at the source position and orientation. Only untransformed occurrences are supported in this step.

## [Step 0016] - 2026-12-01

### Public API and behavior

- **Added:** Use `@component` on a class with a `build()` method to define a reusable component. Each call to the decorated class creates a new component; defining the class alone creates no geometry. Existing `with Component(...)` blocks still work.

## [Step 0015] - 2026-12-01

### Public API and behavior

- **Added:** `with Component(name):` groups separate solid bodies in a named component. The first occurrence is at the origin, without rotation. Bodies are not joined automatically. Copies, placement, grounding and nested components are not yet supported.

## [Step 0014] - 2026-12-01

### Public API and behavior

- **Added:** `Forge.configure_logging(path, level="INFO")` enables session logs before model loading. `session_directory` gives the log directory. CLI: `--log-dir` and `--log-level`. Logs separate readable messages from SolidCraft command traffic. Close Forge or leave its context to finish logging. No change to geometry or output generation.

## [Step 0013] - 2026-12-01

### Public API and behavior

- **Changed:** A model script no longer needs a `model` assignment to create independent bodies. Each final shape becomes a separate solid; shapes are not joined automatically. Existing scripts with an explicit `model` assignment still work.

## [Step 0012] - 2026-12-01

### Public API and behavior

- **Added:** Extrude a profile or completed sketch with `extrude(distance, *, dir=None)`. A positive distance follows the sketch normal; a negative distance reverses it. `dir=Direction.BOTH` divides the total thickness equally on either side of the plane. A tuple specifies signed start and end distances spanning zero. Independent profiles use XY; a Sketch uses its selected plane. SolidCraft supports simple closed regions and strictly nested rectangle/circle pairs, not arbitrary region selection.

## [Step 0011] - 2026-11-30

### Public API and behavior

- **Added:** `Sketch(name="Sketch", plane=Plane.XY)` collects 2D geometry in sketch coordinates. Geometry can be changed inside the `with` block, but not after it closes. `Rectangle2D`, `Circle2D(d=...)`, 2D `move()` and planar Boolean operators define profiles. No solid or implicit Boolean union is created. Independent planar Boolean expressions can be inspected but cannot be generated in CAD until S0012.

## [Step 0010] - 2026-11-30

### Public API and behavior

- **Added:** `Shape.on(target, *, x=0, y=0)` places the bottom of a shape against a named reference plane and applies X/Y offsets in that plane in mm. `Shape.align(target, child)` translates one reference plane along its normal until it coincides with the other; the planes must already be parallel or antiparallel. No rotation or Boolean union is performed by `align()`. Neither method requires the target to have been created in CAD. References to Boolean results and non-cardinal references are not supported.

## [Step 0009] - 2026-11-30

### Public API and behavior

- **Added:** `Shape.attach(target, child)` positions two named primitive references with opposing normals and aligned local X axes. For example, `cyl.attach(box.right, cyl.bottom)` places a cylinder against the right side of a box without joining the bodies. Available references are `origin`, `center`, `top`, `bottom`, `left`, `right`, `front` and `back`. Cylinder end references follow its original axis, rather than its bounding box. The original shapes are unchanged. Persistent CAD constraints, offsets and references to Boolean results are not supported.

## [Step 0008] - 2026-11-30

### Public API and behavior

- **Added:** Set a primitive's local origin with `anchor=Anchor.BOTTOM` or another bounding-box anchor. `Shape.at(x=0, y=0, z=0, *, anchor=None)` places that origin at absolute coordinates in mm, replacing its previous position. An explicit `anchor` in `at()` places a different point on the primitive's bounding box without changing its local origin. A Boolean result uses the left-hand shape's origin; `move()` and `at()` translate the entire result. Explicit anchors for Boolean results are not supported.

## [Step 0007] - 2026-11-30

### Public API and behavior

- **Added:** `Cylinder(*, d, h, axis=Axis.Z)` and `Sphere(radius)` create solids centered at the origin. All dimensions must be finite and positive, in mm. Set the cylinder direction with `Axis.X`, `Axis.Y`, `Axis.Z`, the strings `X`, `Y`, `Z` or a nonzero `Vector(x, y, z)`. Vector length does not affect cylinder height. Sphere has no axis argument. Origin selection with primitive anchors is not yet available.

## [Step 0006] - 2026-11-30

### Public API and behavior

- **Added:** `a - b` subtracts the right-hand shape from the left-hand shape; `a & b` creates their intersection. SolidCraft supports ordered, nested Boolean operations, including compound cutting tools. Operations leaving one solid have been tested; general results with multiple bodies have not.

## [Step 0005] - 2026-11-30

### Public API and behavior

- **Changed:** SolidCraft can generate connected unions of primitives and translate them using the existing Box, `move()` and `+`/`|` syntax. A connected union produces one body.
- **Added:** `--backend solidcraft --connector-fixture path` uses recorded command exchanges instead of connecting to SolidCraft. This mode does not produce CAD geometry or measurements.

## [Step 0004] - 2026-11-30

### Public API and behavior

- **Added:** `Shape.move(x=0, y=0, z=0)` translates a shape by relative distances in mm. Both `a + b` and `a | b` define a Boolean union. Box is centered on all three axes. The resulting model definition can be inspected, but neither backend can generate moved or joined bodies until S0005.

## [Step 0003] - 2026-11-30

### Public API and behavior

- **Added:** Test model execution without a CAD system using `StubBackend()` with `Forge.configure_backend()` or `--backend stub`. The stub accepts one Box and returns simulated body names and execution IDs. Read `backend.trace` after the session closes; a new session resets IDs and trace. The stub cannot measure geometry, save CAD files or produce screenshots. SolidCraft and loading without a CAD connection remain available.

## [Step 0002] - 2026-11-30

### Public API and behavior

- **Added:** Generate a box in SolidCraft with `Forge.configure_backend(SolidCraftBackend())`. Configure the backend before entering the Forge context, which opens and closes the CAD session. Call `execute(ir)` to create the box and, as needed, `measure()`, `save(path)` or `screenshot(path, view=..., width=..., height=...)`. CLI: `--backend solidcraft`, optionally `--save path`. Loading without a CAD connection is still possible. Only a single box can be generated.

## [Step 0001] - 2026-11-30

### Public API and behavior

- **Added:** `Box(60, 40, 10)` defines a 60 × 40 × 10 mm box centered at the XYZ origin. `Forge().load_model(path)` reads a trusted Python model file and returns `ModelIR` without opening a CAD session. Return a Shape directly from the script; no public `Model` wrapper is needed. Use `python -m forge path/to/model.py` to inspect the model definition. Only Box is supported in this step.

## [Step 0000] - 2026-11-30

### Infrastructure and tooling

- Created the repository and shared development tools. No CAD functionality or test results are recorded for this step.
