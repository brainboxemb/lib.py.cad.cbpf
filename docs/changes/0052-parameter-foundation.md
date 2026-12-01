# Change 0052 — Parameter foundation and unit intent

Status: proposed for review, 2026-12-01 (#145). No source implementation.
Priority approved before patterns; precise public contract still open.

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

DEV currently loads trusted flat scripts with runpy. Scope proposal:
automatic numeric or symbolic declarations at model.py module scope,
plus separately qualified reusable component inputs later. Do not
intercept arbitrary local variables, loop counters, imported modules,
object assignments or booleans. A normal Python import/execution must
not be globally modified. Review bounded source transformation at Forge
load boundary versus a declared model scope. Explicit Parameter fallback
for programmatic use without source loading. Only publish reachable
declarations, with transitive dependencies; report unused declarations
separately. Uppercase values remain ordinary constants; underscore
inputs are ordinary build-time values, never native parameters.
pv() explicitly takes the present numeric value and breaks native
dependency for that use. Track pv-only usage and document that native
edits do not rerun Python control flow.

Review derived declarations (e.g. inner_mm = width_mm - 2*wall_mm):
prefer native named dependent parameters, not flattened independent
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

Proposed S29 declarations, typed scalar core, primitive native edit
proof; S30 symbolic sketches, paths, extrusion and transforms;
separate later component and bounds reference review. Exact boundaries
subject to design approval. No implementation authorized by this draft.
