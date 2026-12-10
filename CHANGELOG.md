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

- **Fixed:** Box, Cylinder and Sphere now preserve any constructor `anchor` when editable dimensions change. Primitive `at(..., anchor=...)` with a different datum and ordered `move()`/`rotate()` retain symbolic origins and dependencies instead of freezing initial coordinates. No signature change. Relative `attach()`/`on()`/`align()` still require numeric reference positions in this checkpoint; unsupported geometry or lowering reports a structured diagnostic.

## [Step 0044] - 2026-12-02

### Public API and behavior

- **Added:** `RoundedRectangle2D(length, width, *, radius)` creates a centered rounded rectangle; radius must be positive and below half the shorter side. `Ellipse2D(length, width)` uses local X/Y diameters; edits that swap the major/minor axes or make them equal are not qualified. `RegularPolygon2D(sides=..., across_flats=... | across_corners=...)` requires exactly one size and a fixed even side count from 4 to 200; symbolic center movement is not qualified. All three support existing sketch/extrusion workflows but not named contour references.
- **Removed:** Frontend `segment_names()` and `vertex_names()` are replaced by `.segments.names` and `.vertices.names` on named profiles. Update existing calls accordingly.

## [Step 0043] - 2026-12-02

### Public API and behavior

- **Added:** `Hole(d=..., depth=Depth.THROUGH_ALL, direction=None)` creates a target-dependent drill operation, not a standalone cutter. A positive depth gives a blind hole. `CounterboreHole` adds `counterbore_d` and `counterbore_depth`; `CountersinkHole` adds `countersink_d` and `countersink_angle=90`; `ThreadedHole(thread="M6", ...)` defines a tapped hole, cosmetic unless modeled. Use `hole.at(x,y,z)` with an explicit inward direction and an entry on the actual receiver surface, or `hole.on(target, x=0, y=0)` for face-local placement that follows upstream geometry. Apply using `body - hole` in this snapshot (changed in S0052). Ambiguous faces and mismatched receiver snapshots fail.

## [Step 0042] - 2026-12-02

### Public API and behavior

- **Changed:** **Breaking change:** Linear, rectangular and circular sketch/body/feature patterns replace the old `alignment="left"`/`"right"` vocabulary with `"start"` (original at the start) and `"end"` (original at the end); `"center"` remains valid. The default changes from `"right"` to `"start"`. Review explicit alignment values against the desired original position. The original stays fixed and counts include it. `reversed=True` reverses placement and the extra side of an even centered count. Rectangular patterns accept paired values. Path patterns have no alignment argument. General feature mirror and multi-feature groups remain deferred.

## [Step 0041] - 2026-12-02

### Public API and behavior

- **Added:** `body.vertices` and `body.segments` are read-only authored-reference mappings; use `.names` for ordered names and `["name"]` for a typed reference. Planar profiles expose equivalent collections. `Edges.from_vertices()` selects surviving edges at named extrusion vertices; `Edges.from_profile("a", sides="both")` selects the named profile boundary at both ends. Names or typed references can be passed; removed, unknown or ambiguous references fail. Supported history includes bounded rigid transforms, rename and material cuts of a single-contour extrusion, not arbitrary 3D topology remapping.

## [Step 0040] - 2026-12-02

### Dependencies and compatibility

- **Changed:** Qualified SolidCraft 0.53.0 in place of 0.50.0 using runtime container v0.3.10. Modeling and application APIs are unchanged; standalone transport now handles server notifications separately from replies. Keep original saved 0.50.0 files if older runtime compatibility is needed: new 0.53 saves use design format 76 and require 0.53 or newer. `chamfer(flip=True)` remains unsupported; plugin-host qualification is separate.

## [Step 0039] - 2026-12-02

### Public API and behavior

- **Added:** `SolidCraftBackend(connector=EmbeddedConnector(host_run))` executes through a synchronous host callback accepting a CAD command name and JSON arguments and returning JSON. No subprocess or MCP handshake is needed in embedded mode. Opening/closing the guest scope does not create, reset or close the host document. File save and screenshot are unsupported through this connector; the host owns persistence, permissions and rollback. This does not claim complete plugin-host qualification.

## [Step 0038] - 2026-12-02

### Public API and behavior

- **Changed:** **Breaking change:** `Forge.load_model(source, *, filename=None)` now accepts trusted Python source text or bytes rather than a path. Migrate filesystem callers to `Forge.load_file_model(path)`. `filename` labels diagnostics (default `<model>`) without opening a file. No path guessing or compatibility alias; both loading methods use the same compiler.

## [Step 0037] - 2026-12-02

### Public API and behavior

- **Added:** `Shape.chamfer(distance, *, distance2=None, flip=False, edges=Edges.VERTICAL)` bevels selected edges. A second positive setback enables an asymmetric chamfer; both distances may be scalar expressions. Uses the same selection as fillet. `flip=True` is rejected by SolidCraft 0.50.0 because reversed bevel orientation is not qualified. No automatic tangent chaining.

## [Step 0036] - 2026-12-02

### Public API and behavior

- **Added:** `Shape.fillet(radius, *, edges=Edges.VERTICAL)` rounds selected edges using a positive radius in mm, including supported scalar expressions. `Edges` and cardinal aliases `TOP`, `BOTTOM`, `LEFT`, `RIGHT`, `FRONT`, `BACK` select supported owner-relative vertical/horizontal/parallel/all edges, cardinal pairs and face boundaries. Explicit XYZ picks are also accepted. Curved horizontal membership requires actual planar evidence; no automatic tangent chaining.

## [Step 0035] - 2026-12-02

### Public API and behavior

- **Added:** `feature(name)` names exactly one cut in the source history as a `Feature` reference; construct cutter geometry before entering the context. `Shape.linear_pattern()`, `rectangular_pattern()`, `circular_pattern()` and `path_pattern()` accept `feature=...` to repeat that cut; without it they copy bodies and produce a terminal multi-body result. Counts include the original. No per-instance suppression or feature configuration is supported. `path_pattern(path=..., count=..., spacing=..., feature=None)` requires a completed principal-plane sketch with one unrounded closed Polygon2D or Path2D contour; copies keep their orientation.

## [Step 0034] - 2026-12-02

### Public API and behavior

- **Added:** `Sketch.extrude(..., profiles=[(x,y), ...])` selects exact closed material regions containing local points. Nested boundaries distinguish disk and surrounding region; the points are not selection radii. A rectangular single-circle grid's `select(indices)` and `exclude(indices)` return a `SketchProfileSelection` usable as `profiles=...`. These select fixed initial zero-based positions without suppressing curves; new positions are not added after edits and deleted curves can invalidate the feature. Circular/mixed selectors are deferred.

## [Step 0033] - 2026-12-01

### Public API and behavior

- **Added:** `Sketch.linear_pattern(source, count=..., spacing=..., direction=Axis.X, alignment="right", reversed=False)` and `rectangular_pattern(source, count=(nx, ny), spacing=..., alignment=..., reversed=..., suppress=None)` create associative rows/grids in sketch coordinates. Counts include the original and may be symbolic; grid spacing accepts one pitch or an X/Y pair. `Sketch.circular_pattern(source, count=..., center=None, angle=360, ...)` uses a fixed local center (origin by default); full turns divide by count, partial turns by count minus one. `Sketch.mirror(source, axis)` creates constrained copies across local X or Y.
- **Added:** Rectangular single-circle grids support `suppress=[(i,j), ...]` for initial generated positions, using construction geometry. Seed suppression and chaining suppressed grids are rejected. Suppression survives edits only while the generated curves survive; deleted/recreated positions lose it. The archived API uses shared or paired alignment/reversal rather than separate second-axis keywords.

## [Step 0032] - 2026-12-01

### Public API and behavior

- **Added:** Explicit local `model = Plate(...)` roots decorated with `@component` expose reachable public numeric class fields or constructor inputs as editable parameters. Ordinary nested component defaults remain fixed; passed symbolic inputs retain identity. Use `Parameter("left__depth_mm", 40)` for a separately named child-local value. Linked copies share definition parameters; distinct names must be globally unique. Automatic include/alias/wildcard publication and body-only class roots are deferred.

## [Step 0031] - 2026-12-01

### Public API and behavior

- **Added:** An explicit module-level `model = local_function(...)` binds a plain local function's arguments, defaults and overrides as editable inputs when numeric and geometry-reachable. Ordinary helpers remain ordinary Python; existing Parameter identity is retained. Bare calls, imported/decorated functions and variadic roots do not select this mode.
- **Changed:** **Breaking change:** `num()` replaces `pv()` without an alias. Replace imports and calls to `pv` with `num`. It evaluates in canonical mm/degrees without changing the source expression. Public assignments of its result can create a separate editable parameter; use a private or uppercase variable for a fixed Python value.

## [Step 0030] - 2026-12-01

### Public API and behavior

- **Changed:** Scalar expressions can drive planar dimensions, polygon/path coordinates and corner radii, scalar extrusion distances and supported translations and rotations. Authored units are retained in the parameter table; arithmetic and `pv()` use canonical mm/degrees. Symbolic interval bounds, symbolic anchors and origin-dependent placement after symbolic movement remain deferred.
- **Added:** `cadmath` functions `min`, `max`, `sqrt`, `abs`, `round`, `floor` and `atan` retain symbolic dependencies. `sqrt`, `round` and `floor` require unitless input; `atan` returns degrees. `cadmath` rounding uses half-away-from-zero at ties, not Python's built-in rounding rule.

## [Step 0029] - 2026-12-01

### Public API and behavior

- **Added:** `Parameter(name, value, *, unit=None)` and direct public numeric module assignments define symbolic values. Only geometry-reachable declarations become editable parameters; leading underscores and uppercase constants are not automatically published. `pv()` takes a numeric snapshot; `half()` and `midpoint()` retain dependencies. Centered Box, Cylinder and Sphere dimensions support lengths in mm and unitless scaling. Non-center symbolic anchors, sketches, transforms, non-mm unit conversion and component-local scopes are deferred. Editing a saved parameter does not rerun Python.

## [Step 0028] - 2026-12-01

### Public API and behavior

- **Added:** `Path2D(elements)` authors one closed contour with `Start`, `LineTo`, `LineBy`, `Left`, `Right`, `Up`, `Down`, `ArcTo`, `ArcBy` and `Close`. `ArcTo(through=..., end=..., name=None)` uses absolute sketch coordinates for a three-point arc; `ArcBy` uses relative coordinates. Named segments and corner radii share the Polygon2D contour model. Open paths and center/tangent arc forms are not included.

## [Step 0027] - 2026-12-01

### Public API and behavior

- **Added:** `Polygon2D(points)` accepts `(x, y, radius)` rows and named `(name, (x, y, radius))` rows. The radius rounds the theoretical line-to-line corner with a tangent arc; each radius is independent and semantic vertex/segment names survive. Existing XY rows remain valid. Impossible radii are rejected rather than reduced automatically.

## [Step 0026] - 2026-12-01

### Public API and behavior

- **Added:** `Polygon2D(points)` creates a closed straight-sided profile from ordered XY points, optionally mixing `(name, (x, y))` rows with unnamed points. Closure is implicit; each name labels the vertex and its outgoing edge. `segment_names()` and `vertex_names()` return ordered semantic names without a backend.

## [Step 0025] - 2026-12-01

### Public API and behavior

- **Changed:** `Sketch(plane=...)` accepts a standard `Plane`, authored cardinal datum or actual `Face` reference; coordinates use the selected support frame. `Sketch.extrude(through_all=True)` authors a deferred through-all tool, which must be explicitly subtracted from the exact face-support body. Do not pass `distance` or `dir` with `through_all=True`. Finite extrusion behavior is unchanged; no implicit cut or infinite standalone body is created.

## [Step 0024] - 2026-12-01

### Public API and behavior

- **Added:** `Shape.face(Faces.TOP)` selects a real planar surface by cardinal outward normal in owner coordinates and returns a `Face` reference tied to the exact Shape. Ambiguous or missing matches fail. This is not a bounds datum or CAD face index. Sketch consumption is introduced in S0025.

## [Step 0023] - 2026-12-01

### Public API and behavior

- **Changed:** `Shape`, `Component` and `Occurrence` use the same rotation call forms: `rotate(Axis.Z, 45)`, `rotate(axis=Axis.Z, angle=45)` or keyword-only XYZ degrees. Mixed forms and incomplete axis/angle pairs fail. **Breaking change:** S0018–S0022 occurrence/component calls using positional XYZ values must use `rotate(x=..., y=..., z=...)` instead. Body rotation returns a new handle; component/occurrence rotation still updates the same placement handle.

## [Step 0022] - 2026-12-01

### Public API and behavior

- **Added:** `Shape.rotate(Axis.Z, 45)` or `Shape.rotate(x=..., y=..., z=...)` rotates geometry in degrees about its authored origin, preserving the pivot, body identity and name. XYZ rotations use the owner's axes in X-Y-Z order; zero angles are a no-op. No arbitrary axis or explicit pivot is supported. Component placement is unaffected.

## [Step 0021] - 2026-12-01

### Public API and behavior

- **Added:** `Shape.copy(*, name=None)` creates an independent body from a current root, retaining the source in an active authoring context. `Shape.rename(name)` returns a new handle with unchanged geometry; assign the result for further expressions. Primitive constructors and extrusions accept `name=...`; `Shape.name` returns the authored name or `None`. These names are distinct from automatically assigned CAD identities. Unlike component copying, body copying does not share a definition.

## [Step 0020] - 2026-12-01

### Public API and behavior

- **Added:** `Shape.mirror(plane)` reflects a body across `Plane.XY`, `Plane.XZ` or `Plane.YZ` through its owner's origin. The reflected result replaces the source among final bodies, but preserves its CAD feature history. Component/occurrence placement is not mirrored.

## [Step 0019] - 2026-12-01

### Public API and behavior

- **Added:** Components can own nested component occurrences. `Component(name, occurrence_name=...)`, `@component(name=...)`, factory `name=...` and `copy(name=...)` distinguish definition and occurrence names. `Component.child(name)` and `Occurrence.child(name)` return read-only child references; missing or ambiguous names fail. No solver or locking is provided.

## [Step 0018] - 2026-12-01

### Public API and behavior

- **Added:** `Component` and `Occurrence` support relative `move(x=..., y=..., z=...)`, relative `rotate(x=..., y=..., z=...)` in degrees, and absolute `at(x=0, y=0, z=0, *, rotation=None)`. Omit `rotation` to preserve orientation, or supply an XYZ tuple. Methods update the same occurrence handle, not the shared definition. Copies inherit the pose at copy time; subsequent moves are independent.

## [Step 0017] - 2026-12-01

### Public API and behavior

- **Added:** `Component.copy()` and `Occurrence.copy()` create linked occurrences of the same definition without rebuilding geometry. Copies inherit the source pose; only identity poses are supported in this step.

## [Step 0016] - 2026-12-01

### Public API and behavior

- **Added:** `@component` turns a model class with `build()` into a reusable component factory. Calling the decorated class authors a fresh component; declaration alone does not. Existing explicit `Component` contexts remain supported.

## [Step 0015] - 2026-12-01

### Public API and behavior

- **Added:** `with Component(name):` collects independent solid roots into a named component, initially with one occurrence at identity placement. It does not implicitly join them. Copying, placement, grounding and nesting are deferred.

## [Step 0014] - 2026-12-01

### Public API and behavior

- **Added:** `Forge.configure_logging(path, level="INFO")` enables per-session logs before model loading; `session_directory` exposes their location. CLI: `--log-dir` and `--log-level`. Logs separate readable diagnostics from SolidCraft communication. Close Forge or leave its context to finish logging. No modeling behavior or automatic geometry output changes.

## [Step 0013] - 2026-12-01

### Public API and behavior

- **Changed:** Scripts can declare independent root bodies without assigning a `model` variable. Each root becomes a separate physical body, not an implicit union. Existing explicit `model` scripts remain valid.

## [Step 0012] - 2026-12-01

### Public API and behavior

- **Added:** Profile and `Sketch.extrude(distance, *, dir=None)` create a solid. A signed scalar follows/reverses the sketch normal, `dir=Direction.BOTH` splits total thickness equally, and a tuple gives signed extent bounds spanning zero. Independent profiles use XY; named sketches retain their plane. SolidCraft support is limited to simple closed regions and strictly nested rectangle/circle pairs; no arbitrary region picking.

## [Step 0011] - 2026-11-30

### Public API and behavior

- **Added:** `Sketch(name="Sketch", plane=Plane.XY)` collects ordered sketch-local 2D entities and freezes on context exit. `Rectangle2D`, `Circle2D(d=...)`, planar `move()` and planar Boolean operators allow independent profile authoring. No solid or implicit Boolean is produced; independent planar material operations are inspectable intent only until S0012.

## [Step 0010] - 2026-11-30

### Public API and behavior

- **Added:** `Shape.on(target, *, x=0, y=0)` mates the child bottom to a cardinal datum and offsets it along the target's tangent axes in mm. `Shape.align(target, child)` makes parallel or antiparallel cardinal planes coincide by translating only along the normal, without rotation. Neither method joins bodies or requires the target to be realized. Composite/noncardinal references are not supported.

## [Step 0009] - 2026-11-30

### Public API and behavior

- **Added:** `Shape.attach(target, child)` mates named primitive references, opposing their normals and aligning their X tangents. Use `cyl.attach(box.right, cyl.bottom)` to orient and position a cylinder without joining it. References include `origin`, `center`, `top`, `bottom`, `left`, `right`, `front` and `back`; cylinder end references follow its original axis, unlike bounds anchors. The inputs are unchanged. Persistent CAD constraints, offsets and composite references are not supported.

## [Step 0008] - 2026-11-30

### Public API and behavior

- **Added:** `anchor=Anchor.BOTTOM` (or another bounds datum) sets a primitive's local origin. `Shape.at(x=0, y=0, z=0, *, anchor=None)` places that origin at absolute mm coordinates, replacing prior placement; an explicit primitive anchor selects another datum without changing the local origin. Composite bodies inherit the left operand's origin, and their `move()`/`at()` moves the completed body. Explicit composite anchors are not supported.

## [Step 0007] - 2026-11-30

### Public API and behavior

- **Added:** `Cylinder(*, d, h, axis=Axis.Z)` and `Sphere(radius)` create centered solids with finite positive dimensions in mm. `Axis.X`, `Axis.Y`, `Axis.Z`, the uppercase strings `X`, `Y`, `Z` and nonzero `Vector(x, y, z)` select cylinder direction; vector magnitude does not change height. Sphere has no axis. Explicit primitive anchors are not yet supported.

## [Step 0006] - 2026-11-30

### Public API and behavior

- **Added:** `a - b` cuts the right operand from the left; `a & b` intersects them. Operand order and nested/composite tools are retained and executed in SolidCraft. The proof covers one surviving solid, not arbitrary multi-body Boolean results.

## [Step 0005] - 2026-11-30

### Public API and behavior

- **Changed:** Existing Box, `move()` and `+`/`|` syntax can now execute connected primitive unions and translations in SolidCraft; the result is one body. The frontend retains the same modeling syntax.
- **Added:** `--backend solidcraft --connector-fixture path` selects scripted protocol exchanges instead of a real CAD connection. Scripted execution does not produce measured CAD geometry.

## [Step 0004] - 2026-11-30

### Public API and behavior

- **Added:** `Shape.move(x=0, y=0, z=0)` records relative translation in mm; `a + b` and `a | b` author the same Boolean union. Box is centered on all three axes. These operations produce inspectable model intent only at this checkpoint: both backends reject moved/combined bodies until S0005.

## [Step 0003] - 2026-11-30

### Public API and behavior

- **Added:** `StubBackend()` can be supplied to `Forge.configure_backend()` or selected with `--backend stub`. It accepts a single Box and returns simulated body names and execution IDs; `backend.trace` remains readable after closing. Each new session resets IDs and trace. Measurement, CAD save and screenshot are unsupported; it is not a geometry engine. Existing SolidCraft and backend-free loading remain available.

## [Step 0002] - 2026-11-30

### Public API and behavior

- **Added:** `Forge.configure_backend(SolidCraftBackend())` selects SolidCraft; entering the Forge context opens a session and exiting closes it. `execute(ir)` creates the Box; `measure()`, `save(path)` and `screenshot(path, view=..., width=..., height=...)` are separate optional operations on that session. Configure the backend before opening it. CLI: `--backend solidcraft`, optionally `--save path`. Existing backend-free loading remains available; this step executes exactly one Box.

## [Step 0001] - 2026-11-30

### Public API and behavior

- **Added:** `Box(60, 40, 10)` authors a 60 × 40 × 10 mm box centered on the XYZ origin. `Forge().load_model(path)` loads trusted Python and returns `ModelIR` without starting a backend. The script returns a Shape directly; no public `Model` wrapper is required. `python -m forge path/to/model.py` inspects the same intent. Sphere and other shapes are not available in this snapshot.

## [Step 0000] - 2026-11-30

### Infrastructure and tooling

- Initial shared tooling and repository bootstrap; no product qualification evidence available.
