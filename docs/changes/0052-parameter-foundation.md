# Change 0052 — Parameter foundation and unit intent

Status: direction accepted by maintainer 2026-12-01 (#145): flat scripts,
function-based models and eventually OO models; readable, distinct module
responsibilities. This is the staged design for review, not an implementation
or blanket approval of all detailed contracts.

## Production comparison

Pinned production Forge 538faa7e999b5b40c111d1a7c105bbceb15c7ce5:
frontend/model_factories.py promotes numeric class fields and model
function arguments. Lower-case class fields are native inputs; _lower_case
fields are Forge/build-time inputs; UPPER_CASE constants stay fixed.
This is not automatic capture of every local Python assignment.
frontend/scalars.py provides Parameter, Expression, pv, half, midpoint,
arithmetic and directional helpers. cadmath provides min, max, sqrt, abs,
round, floor, atan (degrees). scalar_ir.py contains typed literals,
references, unary/binary/power/function nodes. Existing ParameterIR
infers mm for length, deg for angle, empty unit for mixed roles; explicit
unit suffixes are the proposed addition. Old frontend expressions also
contain backend-specific strings; DEV must not duplicate that representation.

## Authored contract candidate

```python
from forge import Box, half, pv

width_mm = 60
depth_mm = 40
height = 10
CLEARANCE = 2
_count = 3

model = Box(width_mm + CLEARANCE, depth_mm, half(height))
```

DEV currently loads trusted flat scripts with runpy. Proposed S29 scope:
only simple, direct module-level assignments to a single public name
are automatic declaration candidates. A bounded AST transformation at
Forge's model-file load boundary wraps the RHS once in a named binding;
classify the resulting scalar at runtime, without evaluating it twice.
Non-scalar values (including bool, strings, geometry, lists and modules)
pass through unchanged. Do not transform imports, loop targets, function
or class bodies, unpacking or attribute assignments. Ordinary helper
functions are valid from S29; passing a parameter into one preserves the
symbolic relationship through supported operations. Ordinary Python imports
and programmatic use are not transformed; offer explicit Parameter for those.

Public numeric candidates become symbolic before use; final reachability
controls native publication, not whether Python receives a symbolic value.
This deliberately means that a top-level numeric temporary can become a
symbolic object even when it never reaches geometry. Use an underscore
for ordinary Python/build-time values, or pv() to take a numeric snapshot.
Do not add implicit float/int/index/bool coercions that hide lost dependencies.
Uppercase numeric constants remain fixed; underscore numeric values stay
build-only. A private expression based on a public parameter is inlined,
not published as a new name (e.g. _offset = half(width_mm) - 2). A public
parameter read by pv() stops the native dependency for that use only.
Warn for pv-only and mixed symbolic/concrete uses; native edits never rerun
Python control flow. Unused declarations are reported but not published;
retain all transitive dependencies of geometry-reachable declarations.

The first slice supports straight-line declarations. Reject rebinding of
an automatic scalar declaration (including augmented assignment or mutation
through control flow) with a source-located diagnostic, not silently stale
native values. Rebinding ordinary geometry variables stays valid. Conditional,
loop-created, chained or destructured parameters are not automatic in S29;
review explicit declarations or separate support if needed. No whole-program
inference, bytecode hooks, global import hooks or source-file rewriting.

Derived direct declarations (e.g. inner_mm = width_mm - 2*wall_mm)
are proposed as native named dependent parameters, not flattened independent
defaults or duplicated expression strings. Reject cycles, conflicting
definitions and unsupported reassignments before backend mutation.
Class/component scopes and explicit publication/aliasing require a
separate proof; same local names must not silently alias.

## Units

Propose suffix _mm, _cm, _m, _in, _ft, _deg, _rad and explicit unitless
intent (_count / _ratio as suffixes, not leading underscore). Keep full
authored names by default, e.g. width_mm; review whether suffix should
be stripped. Explicit unit takes precedence over use-site inference;
reject incompatible dimensional use. For no suffix infer length/angle/
count/ratio from typed use-sites. Mixed roles require explicit review,
not silent conversion. Numeric literals in additive dimensional
expressions take compatible units; scale/divisor literals are unitless.
Canonical numeric evaluation mm and degrees; declared display unit
retained. Test non-mm conversion before supporting suffixes beyond
_mm/_deg/unitless. Do not implement arbitrary dimensional algebra in
the first slice.

## Scalar operations and helpers

One typed neutral scalar expression tree, declaration identity and
dependency graph, numeric evaluation for validation without replacing
symbolic intent. Implement arithmetic + - * / and negation, half(),
midpoint(), pv(). Review power and all existing cadmath operations,
including angle conventions and rounding, against actual native
capabilities; unsupported functions must diagnose rather than bake.
Do not pass backend expression strings through the frontend or use
float coercion to hide dependency loss.

## Bound-relative selectors are separate

Production frontend/selectors.py exports X/Y/Z as _AxisRef tokens
with MIN/CENTER/MAX properties yielding _BoundOffset(axis, reference,
delta). E.g. X.MIN + margin or Y.MAX - margin selects a parent-relative
position. It is not cadmath and not min()/max() of numeric values.
Production anchored feature placement validates expected axis and
preserves symbolic delta. DEV already has explicit authored anchor
and face-reference semantics; review owner-bound references with
symbolic offsets, no implicit global bounding box or duplicate API.
Keep this as a separate review after scalar foundation, before claiming
compatibility; prefer explicit owner when ambiguity exists.

## Native feasibility and qualification

SolidCraft 0.50.0 parameters.add accepts name, expression and unit
(mm, cm, m, in, ft, deg, rad, empty, text). parameters.change edits
saved native history; parameters.list exposes uses/used_by and cycles.
solid.box and solid.extrude accept length expressions; sketch.line and
three-point arcs accept symbolic SnapPoint coordinates; sketch.fillet
accepts a length expression. Schema is feasibility evidence only.
Qualify native parameter table units, dependent expressions, stable
geometry and save/reopen, edit native parameter without rerunning
Python and verify bounds/volume/dependencies. For paths prove shared
endpoints, relative coordinate sums and fillet history. Unsupported
use-sites must diagnose rather than silently produce numeric geometry.

## Staged implementation and qualification

Each step is a complete new snapshot; do not rewrite S1–S28. Each has a
separate design log, pinned production comparison, independent expected IR,
script examples, connector traces and native qualification where applicable.
Use focused active-step CI; finish the runtime reuse/discovery maintenance
(#146/#143) as separate work. The exact S31/S32 contracts are later reviews.

| Step | Scope | Acceptance |
| --- | --- | --- |
| S29 | Flat-script declarations, named dependent parameters, typed scalar IR, arithmetic, half/midpoint/pv, unit intent and native primitive proof | Scope and naming tests, explicit Parameter, unused/pv diagnostics, deterministic dependencies, native parameter table and edit/save/reopen proof on Box and supported primitive dimensions. First qualified units mm/deg/unitless; no claim for others without conversion evidence. |
| S30 | Symbolic geometry and CAD math | Extend existing typed fields through sketches, Polygon2D, Path2D, extrusion, transforms and placement where native support exists; qualify remaining unit conversions and production cadmath functions incrementally. Native edits preserve geometry/history; explicit diagnostics for unsupported sites/functions. |
| S31 (planned) | Function-based root models | Reuse normal Python signature binding, defaults and overrides; root-function selection convention to review (e.g. final explicit root call). Ordinary helper functions remain ordinary; no AST rewrite of arbitrary local assignments. Same name/unit rules and IR, equivalent flat/function models and native-edit proof. |
| S32 (planned) | OO model declarations and component parameter scope | Review explicit class entry/build contract, defaults, overrides, inheritance, shared parent inputs, component-local visibility/aliasing and occurrence identity. Reuse existing Component/Occurrence APIs; no parallel assembly system. Compare with production include= semantics; prove isolation and sharing with native edits. |

Review geometric bound-relative selectors and sketch patterns/profile selection
(#103) after the parameter foundation. Exact ordering of the later OO and
geometry reviews may follow concrete use cases; no numbers reserved for those
additional reviews. No unapproved public contract may be implemented.

## Module ownership and readable code

Use descriptive, small modules with one real responsibility. The proposed
source path is an internal design, not new public CAD API. A preprocessor
is a better name than pre-optimizer: it preserves authored intent and adds
parameter bindings; it must not optimize away symbolic relationships.

```text
forge.py                     # Forge.load_model entry and execution lifecycle
model_loader.py              # load trusted source, execute, select roots
model_parser.py              # Python AST parsing, declaration candidates, locations
model_preprocessor.py        # narrow AST rewrite; no execution or CAD logic
frontend/
    parameters.py            # Parameter/Expression, binding rules, public helpers
    cadmath.py               # supported symbolic math operations
ir/
    scalar.py                # typed neutral scalar expression nodes
    parameter.py             # declarations, dependencies and unit intent
backend/solidcraft/
    translators/parameters.py # native expression/unit lowering and parameter order
    commands/parameters.py    # native add/change command protocol as needed
```

This is a candidate ownership map, not a mandate to create empty modules.
Add S31 function binding and S32 class/component binding as separate modules
only when those behaviors exist. Dependency validation/evaluation may get a
separate neutral module if size warrants it. Keep parser/preprocessor outside
frontend and IR; frontend builds neutral IR, backend owns native syntax,
Forge orchestrates. No SolidCraft strings in frontend, no AST in the backend.
Use straightforward functions/classes with meaningful names, type hints,
Google-style public docstrings, Stepdown Rule (public/high-level first),
and no speculative base classes, forwarding wrappers or generic managers.

Show a direct API -> source binding -> scalar/geometry IR -> native command
trace in documentation, including authored and transformed snippets for
parameter loading. Preserve original filename/line numbers in diagnostics;
make transformed source optional debug evidence, not a separate user input.
Module-level tests must run without a CAD runtime: parser/preprocessor
scope and source locations; frontend scalar construction/evaluation;
IR dependencies, units and validation; connector command/identity mapping.
Integration tests exercise complete user scripts; native tests prove saved
CAD editability rather than merely the presence of a parameter table.

Design impact: REQ-001/002/003/013/024 extend model loading and neutral scalar
intent; REQ-008/027 extend traces and connector proofs; REQ-014 retains real
history dependencies; REQ-016 is addressed by later OO scope; REQ-015 remains
backend-independent IR with explicit unqualified adapter capabilities.
No runtime code, existing snapshots or production Forge changed by this PR.
