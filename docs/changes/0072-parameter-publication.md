# Change 0072 — Input parameters versus derived expressions (S49)

Status: S49 accepted on dev 2026-12-02 (#216, PR #218, final run 46961323913). Insert after S48, before curved slots (now S50) and mounting rail (S51). This supersedes automatic named-dependent binding in changes 0052 and 0053 from S49 onward. Historical snapshots remain unchanged.

## Contract

```python
from forge import Axis, Box, Cylinder, Sphere
size_mm = 50
sphere_radius_mm = size_mm / 1.5
bore_radius_mm = size_mm / 3
body = Sphere(r=sphere_radius_mm, name="CsgCube") & Box(size_mm, size_mm, size_mm)
hole_x = Cylinder(r=bore_radius_mm, h=size_mm, axis=Axis.X)
hole_y = Cylinder(r=bore_radius_mm, h=size_mm, axis=Axis.Y)
hole_z = Cylinder(r=bore_radius_mm, h=size_mm, axis=Axis.Z)
model = body - (hole_x + hole_y + hole_z)
```

Only size_mm is published. Both radius expressions retain native dependency. A direct public numeric module assignment (int/float, not bool) declares an input, whether produced by a literal or ordinary Python computation. A symbolic RHS (including CAD math or a dimensioned constant expression) stays symbolic; no automatic dependent name or alias. Explicit Parameter("radius_mm", size_mm / 3) intentionally publishes a named dependent declaration; preserve its explicit identity, even when assigned to another name. Do not treat aliases as duplicate declarations; retain rebinding diagnostics for actual declarations. Apply the same rule to selected function root arguments; component root already preserves incoming symbolic values. Ordinary Python imports and helper locals are not automatically captured.

A leading underscore suppresses automatic publication, never freezes a symbolic RHS. Uppercase numeric constants retain S47 unit-bearing behavior; unsuffixed numeric constants remain plain Python. num() explicitly takes a concrete snapshot at that use site; assigning its result to a public module variable can create a new independent input, so use a private/local name for build-time values. Native edits never rerun Python control flow. Automatic publication remains geometry-reachable only. No implicit numeric coercion or AST expression evaluation.

## Design and qualification

Keep source loading, parameter binding, neutral IR and native translation separate. Audit module, function and component scopes; explicit named dependents, aliases, units and rebinding. Update intentional named-dependent fixtures to explicit Parameter rather than silently deleting their regression coverage; migrate ordinary derived fixtures and expected IR with independent review. Qualify the exact CSG example (only size_mm in native table, save/reopen, edit 50 to 80, verify closed body and scale-dependent geometry/volume), plus unit and native pattern-count/spacing, CAD math and function-root regressions. Use current-head full qualification; never modify accepted snapshots.

Add an agent/user model-authoring guide preceding API command reference, with tested flat/function/component examples, model source lifecycle, unit/parameter rules, num(), supported operations, validation and version/qualification boundaries. Surface it on development and historical snapshot navigation without presenting S49 behavior as older API. Update Parameter/num YAML contracts and generated documentation; distinguish source authoring from raw native RPC.
