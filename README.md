# Step0029 — Parameter foundation

Approved change 0052, #145. Flat model scripts support automatic named
parameters and symbolic arithmetic; centered Box, Cylinder and Sphere
retain editable native dimensions. Ordinary helper functions may receive
symbolic scalars. Function-root signature binding and OO scopes are later
steps.

Example: [editable parameter box](examples/parameter_box/model.py).
A leading underscore keeps ordinary Python values or private symbolic
expressions out of the native parameter table. Uppercase numeric constants
are not automatically published. Only parameters reachable from geometry
are declared, dependencies first. Use `pv()` for an intentional numeric
snapshot. Native edits never rerun Python control flow.

Implementation: `model_parser.py` recognizes direct public assignments,
`model_preprocessor.py` prepares bindings, `model_loader.py` executes the
trusted source, `frontend/parameters.py` exposes symbolic authoring, and
`ir/scalar.py`, `ir/parameter.py`, `ir/parameter_units.py` own neutral
intent and validation. Native syntax belongs to the SolidCraft translators.

S29 scope: primitive length and dimensionless scaling; non-center symbolic
anchors, geometry references, parametric transforms, sketches, non-mm unit
conversions, and component-local scope remain deferred. See design-log.md
for qualification history and known limits.
