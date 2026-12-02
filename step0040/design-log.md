# Step0028 — Declarative Path2D

Approved change 0051 (#138). Declarative Start, absolute/relative lines,
direction helpers, three-point absolute/relative arcs and explicit Close.
All normalize into the same ContourIR as Polygon2D. Independent type
counters, semantic labels and fillet names are preserved. Radius rounds
the theoretical transition into a line; line-line corners only. Start
radius denotes final-to-first transition. Already-closed paths add no
zero-length closing segment; named/radius no-op Close is rejected.
One shared native contour translator batches consecutive straight runs
and creates exact arcs, then applies independently bound native fillets.

Production comparison pinned 538faa7e999b5b40c111d1a7c105bbceb15c7ce5:
old sketch.profile() builder and separate chain() supported connected
absolute segments and center/tangent forms. DEV intentionally replaces
the closed builder with declarative Path2D, adds relative directions,
semantic names and radius intent; not signature compatible. Open chains,
center/tangent arcs, general constraints and downstream selection are
deferred. No polyline approximation of arcs and no new kernel.

S28-L01: closed contours, line-line radius only, no open chains or
center/tangent arc API. S26 polygon/general planar Boolean limitation
also applies to Path2D. MitCAD remains unqualified.

# Step0027 — Native corner radii

Approved change 0050 and naming design. The common contour IR retains the
theoretical sharp vertex and independent radius intent. Polygon2D accepts
(x,y,radius), including named tuples. Draw one closed polyline then bind
each fillet to its two observed adjacent curve identities; inspect the
resulting actual curves and preserve shortened line identities.
Names include fillet_<vertex-name> in contour order; theoretical vertex
names are not claimed to be physical tangent endpoints.
One native fillet per independent radius; no silent equality constraint
or geometric approximation. Impossible radii are native diagnostics.

Production comparison pinned 538faa7e999b5b40c111d1a7c105bbceb15c7ce5:
old Polygon2D has explicit lines and names, no per-vertex-radius tuple
contract. DEV adds native radius intent and deterministic generated names;
no old ids= or plane/world signature compatibility. No general sketch
constraint or downstream edge selector API.

S27-L01: line-line corner rounding only; mixed path line/arc junctions
deferred. No general 2D Boolean lowering for contours, open paths or
parameter expressions. Native curve identity preservation is required,
not inferred from names. MitCAD not yet qualified.

# Step0026 — Polygon2D and shared contour naming

Approved changes 0050/0051, #136 and #138, 2026-12-01.
Closed contours have ordered theoretical vertices and segments, immutable
local semantic names and local placement. Polygon2D is normalized to this
shared IR; independent and sketch-owned moves preserve name metadata.
One native sketch.line closed=true draws all segments; observed ordered
curve IDs are retained and logged against local names, not guessed IDs.
No general planar kernel; native profile validation owns topology.

Production comparison pinned 538faa7e999b5b40c111d1a7c105bbceb15c7ce5:
production Polygon2D already batches sketch.line and accepts named points
and ids=. DEV preserves named tuples and efficient drawing, chooses names=
and sketch-owned plane instead of plane/world, and adds automatic ordinal
names plus segment_names()/vertex_names(). No claim of old signature
compatibility or downstream named-edge selectors.

S26-L01: general polygon material Booleans are not yet lowered; explicit
sketch collections and extrusion are supported, existing rectangle/circle
containment unaffected. Native self-intersections are not precomputed.
S27 corner fillets and S28 mixed Path2D are separate approved proofs.
Constraints, parameters, open paths, edge/vertex selectors and MitCAD
qualification remain deferred.

S25-L01: Native face finite extrusion is currently qualified only
as a same-source join/cut; independent new body from a native support,
cross-body, cross-group and shifted tool dependencies remain deferred.
Explicit standalone face sketch retains its support body.
S25-L02: Datum sketches have no claimed persistent native topology
link; general mixed planar/solid roots and composite datums deferred.
S25-L03: No profile selection/patterns, parameter/property queries
or arbitrary normals. #103 and later parameter review.
S24-L01: no curved/noncardinal or explicit point/area selectors.
S21-L01 (#122): copy across execution groups or nonzero inherited parent
offsets remains unsupported. No synthetic source rebuild.

Qualification pending: independent IR, scripted observed body/face/sketch
identities, native geometry, exact support, save/reopen and upstream edit.

## Carried limitations

| ID | Limitation | Trigger |
| --- | --- | --- |
| S6-L01 | Native empty intersection rejected by SolidCraft; downstream multi-body/empty operations unsupported | #44 before broader Boolean support |
| S6-L03 | Primitive placement resolved before native history | Feature reference proof |
| S7-L01 | No general rotate or AxisLine | Transform/pattern use case |
| S8-L01 | Composite bounds anchors deferred | Result bounds/topology |
| S8-L02 | No parameter or persistent native dependency | Parametric proof |
| S9-L01 | Primitive datums; no custom handles/corners/edges | Mounting use cases |
| S9-L02 | Cartesian box rotation; repeated relative placement deferred | Rigid transform proof |
| S9-L03 | Immutable snapshot references, not topology handles | REQ-012/013 |
| S10-L01 | On and align use cardinal construction datums | Actual topology queries |
| S10-L02 | Align requires parallel normals; no axis mask | Alignment use case |
| S11-L01 | Standalone named planes; no attached sketch | Attached sketch proof |
| S11-L02 | Rectangle/circle only; general overlapping planar material regions deferred | S12 review |
| S11-L03 | No user constraints, profile chains or associative patterns | Dedicated proof |
| S11-L04 | Curve IDs checked during execution, not yet exposed as reusable feature bindings | Profile/feature pattern proof |




## Explicit inline-naming correction (2026-12-01)

Maintainer explicitly authorized correcting S26–S28 in place before
S28 acceptance. Polygon2D has one point-list argument. Named tuples and
unnamed rows can mix; no parallel names= or ids= input. Names label
the theoretical vertex and outgoing segment, independently allocated
in the existing namespaces. Native geometry and Path2D are unchanged.
The original Git history is retained; requalification is required.

## S29 — Parameter foundation (draft)

Approved direction in change 0052, #145, on 2026-12-01. Initial scalar
IR, frontend arithmetic, parser and narrow preprocessor are independent
modules with unit tests. Ordinary script execution is not yet wired to these
modules; geometry and native lowering remain literal-only until the next
implementation batch. Rebinding detection, unit validation at use sites,
reachability, pv diagnostics, native parameter edit/save/reopen and API
documentation are outstanding. Do not merge as a qualified S29.

Production comparison at 538faa7e999b5b40c111d1a7c105bbceb15c7ce5:
preserve symbolic arithmetic and explicit pv(), half(), midpoint(); extend
declaration recognition to direct public module assignments. Function-based
root parameters and reusable OO scopes remain planned for S31/S32, with
symbolic geometry and cadmath in S30. Existing limitations are carried
forward until individually qualified.

Source loading now executes the bounded AST transformation and tracks module
writes/pv reads. Geometry remains literal-only in this intermediate batch;
parameter IR publication and primitive lowering are being wired separately.

S29 draft now retains scalar IR in Box/Cylinder/Sphere dimensions,
collects reachable named declarations in dependency order, infers the
initial length/unitless roles and renders parameter declarations and native
primitive expressions. Native box center and cylinder base expressions
preserve centered dimensions; original literal command form is retained.
Non-center anchors and symbolic datum calculations are explicitly deferred,
as are component parameter scopes and non-mm conversions. Unit validation,
connector/native edit proofs and documentation remain to be qualified.

## S29 focused qualification

Run 46719746457 passed 352 unit, 46 integration and 106 native tests,
including independent parameter table, dependent Box dimension edits,
save/reopen, unitless ratio edits, and centered Cylinder/Sphere edits.
Static architecture/tool tests passed (47); formatting and the inherited
exact docs operation list failed. Corrected formatting, extended the
expected API list, and linked observed/simulated evidence by execution ID.
Final qualification required. Parameters on non-center anchors, geometric
references, component scopes, sketches, transforms and non-mm unit conversion
remain explicitly outside this proof. No claims of native angle use yet.

## S30 — Parametric geometry (draft)

Approved change 0052; comparison baseline production Forge
538faa7e999b5b40c111d1a7c105bbceb15c7ce5. Preserve the existing public
Rectangle2D, Circle2D, Polygon2D, Path2D, corner radii and extrude signatures
with symbolic scalar input, not a second geometry API. Existing literals must
retain their prior IR and command representations. Extend the single neutral
scalar IR and keep native expression text in backend translators only.

SolidCraft 0.50.0 reference confirms expression-valued rectangle corners,
circle diameters, line points, fillet radii and extrusion distances. Native
edit tests must establish actual geometry changes; the schema alone is not
proof. Start with rectangle/circle and extrude, then contour coordinates and
radii, transformations, CADMath and unit handling. Profile containment tests
must not silently flatten symbolic geometry. Preserve typed failures for
unsupported combinations. REQ-002/003/008/010/013/014/024/027 affected.
S29 candidate is the provisional parent, not an accepted snapshot yet.

Initial candidate implements symbolic dimensions for rectangles, circles and
scalar extrusion, as well as polygon/path coordinates and independent
fillet radius expressions. Relative path coordinates compose neutral IR.
Initial numeric values are used only for structural validation. Native
qualification probes a plate with an editable hole and thickness plus
independent Polygon2D and Path2D radius edits. Symbolic interval bounds,
standalone face sketches, general symbolic planar Booleans and coincident
but non-identical symbolic path endpoints remain explicitly deferred.
CADMath, transform parameters and additional units still outstanding.

Run 46722696522: 359 unit, 50 integration, 107 native and docs passed.
The plate width/hole/thickness native edit passed. Both independent corner
radius edits failed the geometric volume assertion: solver moved free contour
points while changing radius. This is a genuine shape-stability problem,
not an acceptable approximation. Keep the tests; investigate fixing sharp
vertices or driving dimensions before native fillets. Added a direct native
fixed-vertex probe and edited-sketch/trace capture. No change to expected volume.

Native probe 46723408890 proved fixing the original literal vertices before
filleting retains the correct area after radius change. Production candidate
now binds literal vertices from actual returned line identities and adds native
point constraints before fillet commands. Expression coordinates are not
frozen by a fix. Qualification must verify both literal and mixed cases;
no historical literal-only command form changes. Native curve identity remains
separate from point constraints.

Transform candidate: symbolic move/at create ordered BodyMoveIR even for
primitives; literal primitive placement remains unchanged. Symbolic rotation
uses ordered native principal-axis moves (X then Y then Z) around the authored
literal origin, while literal rotations retain the existing rigid matrix.
Degree use sites are explicit in dependency resolution. Initial zero symbolic
values must not be optimized away. Source origins involving earlier symbolic
moves and explicit symbolic anchor selection remain unsupported until proven.
Native regressions check changed bounds, unchanged volume and body identity.

Units candidate keeps the complete authored names and display units, with
canonical mm/deg numeric evaluation. A direct numeric declaration uses its
explicit unit; arithmetic literals within dimensional expressions use mm or
degrees consistently, including derived declarations. E.g. width_cm=6 means
60 mm, width_cm-2 means 58 mm, and a dependent inner_cm displays 5.8 cm.
This resolves the compatible-unit literal ambiguity without implicit display
unit arithmetic. Tests cover cm/m/in/ft and rad, dependent native geometry,
parameter table display versus canonical values, and edits. Native capability
must pass before acceptance.

CADMath candidate restores production names min/max/sqrt/abs/round/floor/atan
via a public forge.cadmath module with no backend strings, typed FunctionIR,
canonical evaluation and native lowering. First slice restricts sqrt/round/floor
to unitless input/output; atan takes a unitless input and returns degrees.
Min/max/abs preserve compatible dimension roles. Native multi-function edits
must be qualified; rounding tie behavior still needs an explicit native probe.

Run 46725494337 before CADMath changes passed 369 unit, 50 integration,
121 native and one docs test: mixed symbolic contour width/radius edits,
relative/absolute moves, single/compound rotations and all display units
cm/m/in/ft/rad passed. Static failures were formatting and type annotations,
not geometry failures. Corrected typing without modifying those assertions.
CADMath now has one executable user script and independent expected IR;
its operation support is evidence-driven, not assumed from the old API.

Planar placement candidate extends the existing entity.move(x,y) contract
both inside Sketch and for independent profiles. IR retains the position
expression; native rectangle corner and center, circle center and contour
coordinates consume it without numeric baking. The native hole-position test
checks the actual edited circle center, not only unchanged plate volume.

Run 46726442377 passed 379 unit, 50 integration and all 122 native tests,
including the full CADMath example and edited geometry. Static/docs failed
on formatting and Griffe's synthetic empty variadic default; normalized that
metadata rather than relaxing signature checks. Added explicit native round
tie verification to settle the production Python/native edge case.

Run 46727160397: static, 381 unit and 50 integration tests green; native
123 passed, including moved-hole center verification. The one failing
native probe proved round(2.5) returns 3 rather than Python's 2. Align the
neutral CADMath convention to native half-away-from-zero and prove both
signs; this explicitly corrects the old Forge Python/native inconsistency
at ties, not a change to Python built-in round. Docs generation found a
Griffe external typing alias while inspecting the new exported module;
restrict module inventory to explicitly exported members and test it.

Added actual flat-script examples and independent expected IR for native
plate, Polygon2D and Path2D parameter edit proofs, with native session,
preview and verification evidence. Public reference examples use these same
scripts; no generated expected fixtures from the implementation.

Focused run 46728111339 passed every gate: static 48, unit 384,
integration 50, native backend 124, docs 1. Separate native arc probe
46728955947 passed all 125 backend tests, including a semicircular Path2D
whose radius edits from 10 to 15 mm. Closed-body status, exact bounds
and analytic volume are independently asserted. Retain the successful
arc test in S30. Restore normal qualification for acceptance.

## S31 — Numeric snapshot naming (candidate)

Maintainer approved change 0054 on 2026-12-01: `num()` is the sole public
numeric snapshot helper, replacing `pv()` without an alias. Same canonical
mm/degree evaluation and diagnostic tracking; no mutation, no new IR or
native operations. Production baseline 538faa7e999b5b40c111d1a7c105bbceb15c7ce5
uses `pv()`; this is an intentional public compatibility break. Historical
S29/S30 remain unchanged. Function-root binding (change 0053) is not yet
approved; no implementation of that contract in this batch.

Focused run 46733257506 passed 48 architecture/tool tests, 387 unit,
50 integration, 125 native and 1 documentation test. Type checks passed.
The static gate failed on one import grouping and one formatting line;
corrected both without changing functional assertions. Requalification
required. Document that a public assignment of a concrete result can
still create a new independent automatic parameter.

## S31 — Function root implementation

Maintainer authorized S31 implementation on 2026-12-01. Change 0053 selects
explicit model = local_function(...) only; bare calls and ordinary helpers
retain existing semantics. Parser selects the call; preprocessor wraps only
that call; loader delegates one inspect.signature binding and checks named
declarations. Existing Parameter identity retained; variadic roots deferred.
Flat and function plate fixtures share independent expected IR and native
save/reopen/edit verification. No class scope or native protocol changes.

## S32 — OO parameter authoring candidate

Maintainer authorized implementation on 2026-12-01. Initial boundary:
plain inherited class fields or normal Python constructor, one construction
and build, explicit standalone model = Plate(...), ordinary nested defaults
fixed, passed expressions preserved, explicit Parameter for independent
child-local names. No automatic include=/alias mapping. Existing
Component/Occurrence identity remains unchanged. Remove the S30 backend
component-parameter guard only with recursive preflight and native proof
of shared and distinct definitions, linked occurrences and save/reopen.
Native names remain explicit user-authored names for this slice, not an
automatic path-to-name scheme. S31 predecessor must be accepted and rebased
before final qualification. Production comparison: pinned 538faa7e retains
class fields and include=; DEV supports fields and constructors but defers
automatic local publication and body-only class roots.

Focused S32 run 46737175581 passed 48 static/tool tests, 405 unit,
51 integration, 128 native and one docs test. Native class-root edit and
shared/local three-body save/reopen/linked occurrence tests passed. The
static gate failed only on one Ruff line and a mypy restriction on direct
class __init__ inspection. Use inspect.getattr_static for constructor
identity (no descriptor execution) and exact Ruff format; add independent
name-conflict and explicit parent identity regressions. Rebase onto accepted
S31 dev 50aa516f before final qualification.

## S33 — Native sketch copy operations (candidate)

Maintainer authorized S33–S37 roadmap on 2026-12-01, change 0056. Preserve
production Forge 538faa7e rectangular_pattern/circular_pattern/mirror
semantics where proven. Typed owner-local source references, original-
inclusive counts, native command binding from actual curves, no copied
circle expansion. Sketch patterns are lowered after seed entities, in
operation order; source chains bind the initial observed curves (not a
promise of dynamic chain growth). Mixed cm/mm cancellation proof run
46738946687 passed native. Added typed same-dimension division in neutral
IR. Native all profiles is explicit for patterned sketches. Initial mirror
supports local X/Y only; circle center is a fixed XY pair. Suppression
probe separate; S34 owns explicit profile selection. No production or
historical source changes. Native qualification pending.

First S33 qualification 46742435318: 418 unit, 51 integration, 131 native
passed; mirror failed the old frame curve-count assertion (native mirror
adds construction geometry), static docs export registration and five
Ruff formatting diffs failed. Rectangular model actually grew from width
700 to 850 mm and 63 to 77 holes; circular count edit also passed.
Suppression probes 46740999139 and 46742522934, artifacts 15539050756 and
15537164110: generated circle construction flags survive pitch, count
expansion/reduction while IDs survive, save/reopen, and native re-enable.
Removed/recreated IDs lose flags. Suppressing seed makes newly generated
copies construction too, so reject it. Add bounded single-circle grid
suppression via observed grid mapping; no hidden repair or static lists.

Run 46743618807 passed 423 unit, 51 integration and all 133 native tests,
including mirror construction identity verification and rectangular circle
suppression edit/reopen/re-enable. Type checks and lint passed. Overall
qualification failed three formatting diffs and a tuple default YAML/source
contract mismatch. Circular center=None now explicitly means local origin;
this avoids a tuple/list metadata mismatch without changing geometry.

## S34 — Profile selection

Approved roadmap change 0057. Native feasibility run 46743892053 passed
136 backend tests (including nested region point selections and shape
pattern probes). Explicit points use exact native region selection;
rectangular grid subsets bind initial observed circle identities, never
rebuild geometry or approximate containment. Grid selection is not
suppression. Circular, multi-curve and mixed selectors remain deferred.

## 2026-12-02 — approved retrospective pattern API correction (0059)

Maintainer explicitly authorized correction of S33/S34. Linear exposes
count, spacing, direction (Axis or planar Vector); rectangular exposes
count=(nx,ny), spacing=pitch or (dx,dy), using sketch-local X/Y. Shared
or paired alignment/reversal replaces second-axis keywords. Both use the
existing RectangularPatternIR and native operation. Prior qualified Git
commits and production Forge remain unchanged. Examples, public metadata,
unit and native tests migrated. Requalification of both snapshots required.

Combined run 46830503979: all functional gates passed (48 static/tool, 436 unit, 51 integration, 140 native, 1 docs; 676 total).
Only two Ruff formatting lines in sketch.py failed; applied exact formatter
output without semantic changes. Final requalification required.

## S35 candidate

Approved named feature context and linear/grid/circular patterns. No speculative history framework; only one named cut in the left history. Native binding uses observed timeline identity. Path authoring remains open. Production comparison 538faa7e: use named feature handles instead of passing an entire Shape as feature. Multi-body patterns terminal. Qualification pending.

First S35 run 46835121169: all 441 unit, 51 integration and 144 native
backend tests passed, including named cylinder-cut feature count 4→6,
linear/circular/rectangular body edits and save/reopen. Static tooling
failed one public export registration check, two mypy errors and lint/
format. Apply exact formatter diff, register Feature result type and
correct narrowing. Final qualification pending. Path authoring remains open.

Path candidate uses one completed principal-plane unrounded closed contour,
ordered observed curves, native identical orientation and associative pitch.
No open-path authoring change. Proof and review #171; not accepted yet.

Second S35 run 46835699675 passed static/types and all functional tests;
API generation failed missing concept mappings for forge.feature and
BodyPatternIR. Corrected actual export inventory and path fixture names.

## S37 — shared native chamfer (candidate)

Approved change 0061 and replanning #178. Compare production Forge
538faa7e999b5b40c111d1a7c105bbceb15c7ce5: preserve chamfer(distance,
distance2=..., flip=..., edges=...) and equal-distance transport when
asymmetric arguments are absent. One neutral EdgeModifierIR and one
native EdgeModifierCommand reuse S36 selection and identity binding.
Native two-distance/flip feasibility #169 pending at this observation.
No implicit tangent chain; named profile and vertex selections belong
to S40. Candidate derived from unaccepted S36; rebase on final accepted
S36, requalify current head, never merge out of order.

Initial direct feasibility 46856866588: two-distance chamfer and both
parameter edits produced the expected volumes and bevel angle magnitudes,
but flip did not demonstrably exchange the bevel orientation when compared
across independently constructed boxes with index picks. 164 other
backend tests passed, including the native dimensional literal test
without a pitch parameter (#176). Follow-up #169 compares point and index
picks on an identical saved source and inspects the native definition.
Do not declare flip qualified merely from an unchanged volume.

## S38 — memory-based model compiler (candidate)

Approved change 0062, #174, #183. All four modified existing source files
from the isolated plugin candidate 2224be8 were checked against this S37
predecessor and are byte-identical to the candidate's original parent
before transplant. Add shared logical-name error normalization using
traceback frame attributes without importing the traceback module; keep
file access handling in Forge. Use a minimal warning sink rather than
mandatory logging. Verify independent checked-in IR, file/memory parity
including new chamfer cases, logical source diagnostics and no application
I/O during self-contained model compilation. Actual plugin host re-pin
and qualification still required. S37 remains pending; do not merge
this candidate before the accepted predecessor is reconciled.

Maintainer approved source-first application API: Forge.load_model(source,
filename=None) accepts str/bytes; Forge.load_file_model(path) reads bytes
and calls the public source API. No path auto-detection or legacy alias.
Standalone file/logging adapters imported lazily; default logical filename
<model>. Migrate all S38 file test callers and CLI, preserve old snapshots.
Real host proof still required. Upgrade to SolidCraft 0.53 is separately
scheduled in #187 after embedded Forge is qualified on the current host.

## S39 — embedded connector support (candidate)

Maintainer-approved direction #174, source-first S38 #185. WIT
craft:plugin/commands.run(command, args) -> result<json, plugin-error>
is the host boundary, not a JSON-RPC server. One SolidCraftBackend
uses either existing stdio session or EmbeddedConnector injected with
a synchronous callback. Embedded open/close only delimit guest scope;
never create/reset/close the host document or widen capabilities.
Normalize actual native JSON at the session boundary to reuse backend
validation; trace the real native requests/replies, not invented RPC.
File save/screenshot stay unsupported through this connector; host owns
document I/O. Inspect.measure is a proposed mapping to qualify in host.
No external process modules or UUID entropy required on embedded path;
execution IDs are backend-local, not native identities. Standalone UUID
behavior and existing protocol fixtures unchanged. Real host proof,
permission errors, rollback, native identities and plugin package size
must be verified before acceptance. S37/S38 predecessor gates remain.

Initial S39 run 46863854017: 48 static tests, 487 unit, 51 integration
and 178 existing real native standalone tests passed. Static overall
gate failed on lint, formatting and one session type-narrowing error;
docs lacked the EmbeddedConnector concept registration. Corrected
these failures. Direct WIT execution is still unqualified; plugin
candidate #6 pins the earlier exact S39 head for host investigation.

## S40 — SolidCraft 0.53 runtime qualification

Maintainer explicitly approved starting the upgrade on 2026-12-02
after the plugin project pinned accepted S39. Change 0064, #187.
Accepted predecessor 307fe5af2e1a120f699746ac1f3609514015e233.
First change only runtime pin to immutable v0.3.10 (SolidCraft 0.53.0)
and independent package identity/documentation. No changes to historical
snapshots or geometry expectations. Compare production Forge v0.30.1
538faa7e: existing model API unchanged; production native Slot Family
volume finding #1038 remains open and does not justify changing tolerances.
Retain existing fail-closed flip restriction until native orientation
proof #184. Run all required active-step gates.

Accepted-pin plugin #6 latest run 46873204989 on 0.50.0 passed 38/39
host cases on each of Linux, Windows and macOS. Remaining diagnostic
case: RustPython syntax error source filename/line and authored runtime
line differ from CPython. This is not a geometry or transport failure;
do not claim a green plugin baseline. User authorized the DEV runtime
upgrade; plugin diagnostic follow-up and its own 0.53 qualification
remain separate. No plugin source edits in S40 baseline.

Baseline run 46874027313: 177 native tests failed with unexpected
tools/call response and one passed; frontend gates unaffected. Upstream
0.53 source crates/mcp/src/server.rs emits resources/list_changed on
design changes and flushes queued server notifications after tool replies.
S39 assumed one incoming line per request. S40 handles valid notification
envelopes separately, retains wire trace, rejects malformed messages and
mismatched response IDs, and bounds notifications per request. Add
scripted and real native tests; no changes to geometry expectations,
embedded connector, model compiler or frontend. The exact native
notification/reply sequence still needs qualification.

Focused native probe 46874865346 on 0.53.0 with corrected session:
179 existing/new native tests passed; both direct flip tests failed
on bevel orientation (index and point picks). Unequal distances,
native parameter edits and save/reopen worked. Keep #184 fail-closed;
no geometry substitute, no changed expectations. Add migration test
with actual published S39 0.50.0 saved parameter box (Git blob
9321633857e86c7a473c9cce8b5a85cd996b2816) and verify native edit/save/reopen.
Official 0.53 release specifies design format 76; retain original old
files because newly saved 0.53 designs require 0.53 or newer.
Observed image digest in baseline run:
sha256:4176c24f7ee45c0074bad51574efe0a7beced4bf5eb18963414f9c303e1a2550.
